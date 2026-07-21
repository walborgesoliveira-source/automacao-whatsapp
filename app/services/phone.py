import re


def normalize_phone(phone: str) -> str:
    digits = re.sub(r"\D", "", phone)
    if len(digits) < 7 or len(digits) > 15:
        raise ValueError("telefone deve conter entre 7 e 15 dígitos")
    return f"+{digits}"

