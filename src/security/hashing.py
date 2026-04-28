import base64
import hashlib
import hmac
import os


def generate_salt() -> str:
    return base64.urlsafe_b64encode(os.urandom(16)).decode("utf-8")


def hash_password(password: str, salt: str) -> str:
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        200_000,
    )
    return base64.urlsafe_b64encode(digest).decode("utf-8")


def verify_password(password: str, salt: str, expected_hash: str) -> bool:
    candidate = hash_password(password, salt)
    return hmac.compare_digest(candidate, expected_hash)
