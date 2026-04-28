import base64
import hashlib


def derive_fernet_key(master_password: str, salt: str) -> bytes:
    key = hashlib.pbkdf2_hmac(
        "sha256",
        master_password.encode("utf-8"),
        salt.encode("utf-8"),
        390_000,
        dklen=32,
    )
    return base64.urlsafe_b64encode(key)
