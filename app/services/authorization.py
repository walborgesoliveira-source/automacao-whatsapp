from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import Client, ClientStatus, TelegramAccount


def find_authorized_telegram_client(db: Session, telegram_user_id: str) -> tuple[Client | None, str]:
    stmt = (
        select(Client)
        .join(TelegramAccount)
        .where(TelegramAccount.telegram_user_id == telegram_user_id, TelegramAccount.active.is_(True))
    )
    client = db.scalar(stmt)
    if client is None:
        return None, "telegram_user_not_registered"
    if client.status != ClientStatus.active:
        return None, f"client_{client.status.value}"
    if not client.automation_enabled:
        return None, "automation_disabled"
    return client, "authorized"
