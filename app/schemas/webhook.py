from typing import Any

from pydantic import BaseModel, Field


class InboundWebhook(BaseModel):
    provider: str = Field(min_length=1, max_length=40)
    event_id: str = Field(min_length=1, max_length=190)
    event_type: str = Field(default="message", max_length=60)
    phone: str = Field(min_length=7, max_length=40)
    payload: dict[str, Any]


class WebhookResult(BaseModel):
    accepted: bool
    duplicate: bool = False
    authorized: bool = False
    action: str


class AuthorizationResult(BaseModel):
    authorized: bool
    client_id: str | None = None
    client_name: str | None = None
    reason: str

