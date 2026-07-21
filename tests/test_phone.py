import pytest

from app.services.phone import normalize_phone


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("+55 (21) 99999-9999", "+5521999999999"),
        ("5521999999999", "+5521999999999"),
        ("21 3333-4444", "+2133334444"),
    ],
)
def test_normalize_phone(raw: str, expected: str) -> None:
    assert normalize_phone(raw) == expected


@pytest.mark.parametrize("raw", ["123", "", "+" + "1" * 16])
def test_reject_invalid_phone(raw: str) -> None:
    with pytest.raises(ValueError):
        normalize_phone(raw)

