from src.data.database import Database
from src.data.repository import VaultRepository


def test_repository_crud(tmp_path):
    db = Database(tmp_path / "vault.db")
    repo = VaultRepository(db)
    entry_id = repo.create_entry(
        {
            "site_name": "Example",
            "site_url": "https://example.com",
            "account_username": "user1",
            "encrypted_password": "token",
            "category": "General",
            "notes": "n",
        }
    )
    rows = repo.list_entries("example")
    assert len(rows) == 1
    repo.update_entry(
        entry_id,
        {
            "site_name": "Updated",
            "site_url": "https://example.com",
            "account_username": "user2",
            "encrypted_password": "token2",
            "category": "Work",
            "notes": "new",
        },
    )
    repo.delete_entry(entry_id)
    assert repo.list_entries("") == []
