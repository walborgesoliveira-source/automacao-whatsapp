from typing import Any

from pydantic import BaseModel


class TelegramWebhookResult(BaseModel):
    accepted: bool
    duplicate: bool = False
    authorized: bool = False
    action: str


class AuthorizationResult(BaseModel):
    authorized: bool
    client_id: str | None = None
    client_name: str | None = None
    reason: str


def extract_telegram_identity(update: dict[str, Any]) -> tuple[str, str | None, str]:
    message = update.get("message") or update.get("edited_message") or update.get("callback_query", {}).get("message")
    sender = update.get("callback_query", {}).get("from") or (message or {}).get("from")
    if not sender or "id" not in sender:
        raise ValueError("update sem usuário remetente")
    event_type = "callback_query" if "callback_query" in update else "message"
    return str(sender["id"]), sender.get("username"), event_type
