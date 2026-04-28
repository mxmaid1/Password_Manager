from src.core.validation import validate_password_strength, validate_required
from src.data.repository import UserRepository
from src.security.hashing import generate_salt, hash_password, verify_password
from src.security.key_manager import derive_fernet_key


class AuthService:
    def __init__(self, user_repository: UserRepository) -> None:
        self.user_repository = user_repository

    def has_any_account(self) -> bool:
        return self.user_repository.has_any_user()

    def create_master_account(self, username: str, password: str, confirm: str) -> None:
        error = validate_required(username, "Username") or validate_required(password, "Master password")
        if error:
            raise ValueError(error)
        if password != confirm:
            raise ValueError("Passwords do not match.")
        strength_error = validate_password_strength(password)
        if strength_error:
            raise ValueError(strength_error)
        if self.user_repository.get_user(username):
            raise ValueError("Username already exists.")
        salt = generate_salt()
        password_hash = hash_password(password, salt)
        self.user_repository.create_user(username, password_hash, salt)

    def login(self, username: str, password: str) -> bytes:
        user = self.user_repository.get_user(username)
        if not user:
            raise ValueError("Invalid credentials.")
        if not verify_password(password, user["salt"], user["password_hash"]):
            raise ValueError("Invalid credentials.")
        return derive_fernet_key(password, user["salt"])
