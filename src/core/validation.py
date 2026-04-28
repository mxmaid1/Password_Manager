from urllib.parse import urlparse


def validate_required(text: str, label: str) -> str | None:
    if not text.strip():
        return f"{label} is required."
    return None


def validate_password_strength(password: str) -> str | None:
    if len(password) < 10:
        return "Password must be at least 10 characters."
    checks = [
        any(c.isupper() for c in password),
        any(c.islower() for c in password),
        any(c.isdigit() for c in password),
        any(not c.isalnum() for c in password),
    ]
    if sum(checks) < 3:
        return "Password must include at least 3 types: upper, lower, digits, symbols."
    return None


def validate_optional_url(url: str) -> str | None:
    if not url.strip():
        return None
    parsed = urlparse(url)
    if not parsed.scheme or not parsed.netloc:
        return "URL format is invalid."
    return None
