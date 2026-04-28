import json
from pathlib import Path
from typing import Any

from src.core.validation import validate_optional_url, validate_required
from src.data.repository import VaultRepository
from src.security.encryption import EncryptionService


class VaultManager:
    def __init__(self, vault_repository: VaultRepository, encryption_service: EncryptionService) -> None:
        self.vault_repository = vault_repository
        self.encryption_service = encryption_service

    def list_entries(self, query: str = "") -> list[dict[str, Any]]:
        records = self.vault_repository.list_entries(query)
        return [
            {
                **record,
                "password": self.encryption_service.decrypt(record["encrypted_password"]),
            }
            for record in records
        ]

    def _validate_entry(self, payload: dict[str, Any]) -> None:
        error = validate_required(payload.get("site_name", ""), "Site/App name")
        if error:
            raise ValueError(error)
        error = validate_required(payload.get("account_username", ""), "Account username")
        if error:
            raise ValueError(error)
        error = validate_required(payload.get("password", ""), "Password")
        if error:
            raise ValueError(error)
        url_error = validate_optional_url(payload.get("site_url", ""))
        if url_error:
            raise ValueError(url_error)

    def create_entry(self, payload: dict[str, Any]) -> int:
        self._validate_entry(payload)
        repository_payload = {
            **payload,
            "encrypted_password": self.encryption_service.encrypt(payload["password"]),
        }
        return self.vault_repository.create_entry(repository_payload)

    def update_entry(self, entry_id: int, payload: dict[str, Any]) -> None:
        self._validate_entry(payload)
        repository_payload = {
            **payload,
            "encrypted_password": self.encryption_service.encrypt(payload["password"]),
        }
        self.vault_repository.update_entry(entry_id, repository_payload)

    def delete_entry(self, entry_id: int) -> None:
        self.vault_repository.delete_entry(entry_id)

    def export_backup(self, backup_path: Path) -> None:
        entries = self.vault_repository.list_entries("")
        backup_path.write_text(json.dumps(entries, indent=2), encoding="utf-8")

    def import_backup(self, backup_path: Path) -> None:
        data = json.loads(backup_path.read_text(encoding="utf-8"))
        for entry in data:
            entry.pop("id", None)
            entry.pop("created_at", None)
            entry.pop("updated_at", None)
            self.vault_repository.create_entry(entry)
