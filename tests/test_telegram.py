import pytest

from app.schemas.telegram import extract_telegram_identity


def test_extract_message_sender() -> None:
    update = {"update_id": 1, "message": {"from": {"id": 12345, "username": "cliente"}}}
    assert extract_telegram_identity(update) == ("12345", "cliente", "message")


def test_extract_callback_sender() -> None:
    update = {"update_id": 2, "callback_query": {"from": {"id": 67890}}}
    assert extract_telegram_identity(update) == ("67890", None, "callback_query")


def test_reject_update_without_sender() -> None:
    with pytest.raises(ValueError):
        extract_telegram_identity({"update_id": 3})
