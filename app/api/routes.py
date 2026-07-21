import hmac
import logging
from typing import Any

from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlalchemy import select, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.db.session import get_db
from app.models.entities import WebhookEvent
from app.schemas.telegram import AuthorizationResult, TelegramWebhookResult, extract_telegram_identity
from app.services.authorization import find_authorized_telegram_client

router = APIRouter()
logger = logging.getLogger(__name__)


def verify_telegram_secret(
    x_telegram_bot_api_secret_token: str = Header(default=""),
) -> None:
    expected = get_settings().automacao_telegram_webhook_secret
    if not hmac.compare_digest(x_telegram_bot_api_secret_token, expected):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="invalid webhook credential")


@router.get("/health/live")
def live() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/health/ready")
def ready(db: Session = Depends(get_db)) -> dict[str, str]:
    db.execute(text("SELECT 1"))
    return {"status": "ready"}


@router.get("/api/v1/telegram/authorization/{telegram_user_id}", response_model=AuthorizationResult)
def authorization(telegram_user_id: str, db: Session = Depends(get_db)) -> AuthorizationResult:
    if not telegram_user_id.isdigit():
        raise HTTPException(status_code=422, detail="telegram_user_id inválido")
    client, reason = find_authorized_telegram_client(db, telegram_user_id)
    if client is None:
        return AuthorizationResult(authorized=False, reason=reason)
    return AuthorizationResult(
        authorized=True, client_id=str(client.id), client_name=client.name, reason=reason
    )


@router.post(
    "/api/v1/telegram/webhook",
    response_model=TelegramWebhookResult,
    dependencies=[Depends(verify_telegram_secret)],
)
def telegram_webhook(update: dict[str, Any], db: Session = Depends(get_db)) -> TelegramWebhookResult:
    update_id = update.get("update_id")
    if not isinstance(update_id, int):
        raise HTTPException(status_code=422, detail="update_id ausente ou inválido")

    event_id = str(update_id)
    existing = db.scalar(
        select(WebhookEvent).where(
            WebhookEvent.provider == "telegram", WebhookEvent.provider_event_id == event_id
        )
    )
    if existing:
        return TelegramWebhookResult(
            accepted=True, duplicate=True, authorized=existing.authorized, action="ignored_duplicate"
        )

    try:
        telegram_user_id, _, event_type = extract_telegram_identity(update)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    client, reason = find_authorized_telegram_client(db, telegram_user_id)
    authorized = client is not None
    action = "queue_for_processing" if authorized else "human_only_no_automatic_reply"
    event = WebhookEvent(
        provider="telegram",
        provider_event_id=event_id,
        normalized_phone=None,
        event_type=event_type,
        authorized=authorized,
        status="authorized" if authorized else "ignored_unauthorized",
        payload=update,
    )
    db.add(event)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        return TelegramWebhookResult(accepted=True, duplicate=True, action="ignored_duplicate")

    logger.info(
        "telegram_update_processed",
        extra={"update_id": update_id, "authorized": authorized, "reason": reason},
    )
    return TelegramWebhookResult(accepted=True, authorized=authorized, action=action)
