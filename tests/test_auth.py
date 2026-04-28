from src.core.auth import AuthService
from src.data.database import Database
from src.data.repository import UserRepository


def test_create_and_login(tmp_path):
    db = Database(tmp_path / "vault.db")
    service = AuthService(UserRepository(db))
    service.create_master_account("master", "StrongPass!123", "StrongPass!123")
    key = service.login("master", "StrongPass!123")
    assert isinstance(key, bytes)


def test_invalid_login(tmp_path):
    db = Database(tmp_path / "vault.db")
    service = AuthService(UserRepository(db))
    service.create_master_account("master", "StrongPass!123", "StrongPass!123")
    try:
        service.login("master", "wrong")
        assert False
    except ValueError:
        assert True
