from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import Client, ClientPhone, ClientStatus


def find_authorized_client(db: Session, normalized_phone: str) -> tuple[Client | None, str]:
    stmt = (
        select(Client)
        .join(ClientPhone)
        .where(ClientPhone.normalized_phone == normalized_phone, ClientPhone.active.is_(True))
    )
    client = db.scalar(stmt)
    if client is None:
        return None, "phone_not_registered"
    if client.status != ClientStatus.active:
        return None, f"client_{client.status.value}"
    if not client.automation_enabled:
        return None, "automation_disabled"
    return client, "authorized"

