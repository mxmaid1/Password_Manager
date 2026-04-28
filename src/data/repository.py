from typing import Any

from src.data.database import Database
from src.utils.helpers import utc_now_iso


class UserRepository:
    def __init__(self, database: Database) -> None:
        self.database = database

    def get_user(self, username: str) -> dict[str, Any] | None:
        with self.database.connect() as conn:
            row = conn.execute(
                "SELECT * FROM users WHERE username = ?",
                (username,),
            ).fetchone()
            return dict(row) if row else None

    def create_user(self, username: str, password_hash: str, salt: str) -> None:
        with self.database.connect() as conn:
            conn.execute(
                """
                INSERT INTO users (username, password_hash, salt, created_at)
                VALUES (?, ?, ?, ?)
                """,
                (username, password_hash, salt, utc_now_iso()),
            )

    def has_any_user(self) -> bool:
        with self.database.connect() as conn:
            row = conn.execute("SELECT 1 FROM users LIMIT 1").fetchone()
            return row is not None


class VaultRepository:
    def __init__(self, database: Database) -> None:
        self.database = database

    def list_entries(self, query: str = "") -> list[dict[str, Any]]:
        where_clause = ""
        params: tuple[Any, ...] = ()
        if query:
            where_clause = "WHERE LOWER(site_name) LIKE ?"
            params = (f"%{query.lower()}%",)
        with self.database.connect() as conn:
            rows = conn.execute(
                f"""
                SELECT * FROM vault_entries
                {where_clause}
                ORDER BY updated_at DESC
                """,
                params,
            ).fetchall()
        return [dict(row) for row in rows]

    def create_entry(self, payload: dict[str, Any]) -> int:
        now = utc_now_iso()
        with self.database.connect() as conn:
            cursor = conn.execute(
                """
                INSERT INTO vault_entries
                (site_name, site_url, account_username, encrypted_password, category, notes, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    payload["site_name"],
                    payload.get("site_url"),
                    payload["account_username"],
                    payload["encrypted_password"],
                    payload.get("category"),
                    payload.get("notes"),
                    now,
                    now,
                ),
            )
            return int(cursor.lastrowid)

    def update_entry(self, entry_id: int, payload: dict[str, Any]) -> None:
        with self.database.connect() as conn:
            conn.execute(
                """
                UPDATE vault_entries
                SET site_name = ?, site_url = ?, account_username = ?, encrypted_password = ?, category = ?, notes = ?, updated_at = ?
                WHERE id = ?
                """,
                (
                    payload["site_name"],
                    payload.get("site_url"),
                    payload["account_username"],
                    payload["encrypted_password"],
                    payload.get("category"),
                    payload.get("notes"),
                    utc_now_iso(),
                    entry_id,
                ),
            )

    def delete_entry(self, entry_id: int) -> None:
        with self.database.connect() as conn:
            conn.execute("DELETE FROM vault_entries WHERE id = ?", (entry_id,))
