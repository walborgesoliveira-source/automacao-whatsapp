import hmac
import logging

from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlalchemy import select, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.db.session import get_db
from app.models.entities import WebhookEvent
from app.schemas.webhook import AuthorizationResult, InboundWebhook, WebhookResult
from app.services.authorization import find_authorized_client
from app.services.phone import normalize_phone

router = APIRouter()
logger = logging.getLogger(__name__)


def verify_webhook_secret(x_webhook_secret: str = Header(default="")) -> None:
    expected = get_settings().webhook_secret
    if not hmac.compare_digest(x_webhook_secret, expected):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="invalid webhook credential")


@router.get("/health/live")
def live() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/health/ready")
def ready(db: Session = Depends(get_db)) -> dict[str, str]:
    db.execute(text("SELECT 1"))
    return {"status": "ready"}


@router.get("/api/v1/authorization/{phone}", response_model=AuthorizationResult)
def authorization(phone: str, db: Session = Depends(get_db)) -> AuthorizationResult:
    try:
        normalized = normalize_phone(phone)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    client, reason = find_authorized_client(db, normalized)
    if client is None:
        return AuthorizationResult(authorized=False, reason=reason)
    return AuthorizationResult(
        authorized=True,
        client_id=str(client.id),
        client_name=client.name,
        reason=reason,
    )


@router.post(
    "/api/v1/webhooks/inbound",
    response_model=WebhookResult,
    dependencies=[Depends(verify_webhook_secret)],
)
def inbound_webhook(body: InboundWebhook, db: Session = Depends(get_db)) -> WebhookResult:
    existing = db.scalar(
        select(WebhookEvent).where(
            WebhookEvent.provider == body.provider,
            WebhookEvent.provider_event_id == body.event_id,
        )
    )
    if existing:
        return WebhookResult(
            accepted=True,
            duplicate=True,
            authorized=existing.authorized,
            action="ignored_duplicate",
        )

    try:
        normalized = normalize_phone(body.phone)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    client, reason = find_authorized_client(db, normalized)
    authorized = client is not None
    action = "queue_for_processing" if authorized else "human_only_no_automatic_reply"
    event = WebhookEvent(
        provider=body.provider,
        provider_event_id=body.event_id,
        normalized_phone=normalized,
        event_type=body.event_type,
        authorized=authorized,
        status="authorized" if authorized else "ignored_unauthorized",
        payload=body.payload,
    )
    db.add(event)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        return WebhookResult(accepted=True, duplicate=True, action="ignored_duplicate")

    logger.info(
        "webhook_processed",
        extra={"provider": body.provider, "event_id": body.event_id, "authorized": authorized, "reason": reason},
    )
    return WebhookResult(accepted=True, authorized=authorized, action=action)

