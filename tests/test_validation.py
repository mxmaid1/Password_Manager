from src.core.validation import validate_optional_url, validate_password_strength, validate_required


def test_validation_required():
    assert validate_required("", "X") == "X is required."
    assert validate_required("ok", "X") is None


def test_password_strength():
    assert validate_password_strength("weak") is not None
    assert validate_password_strength("ValidPass!123") is None


def test_url_validation():
    assert validate_optional_url("https://example.com") is None
    assert validate_optional_url("bad-url") is not None
