from src.data.database import Database
from src.utils.constants import DEFAULT_AUTO_LOCK_SECONDS, DEFAULT_CLEAR_CLIPBOARD_SECONDS


class SettingsRepository:
    def __init__(self, database: Database) -> None:
        self.database = database
        self._seed_defaults()

    def _seed_defaults(self) -> None:
        self.set("auto_lock_seconds", str(DEFAULT_AUTO_LOCK_SECONDS), only_if_missing=True)
        self.set("clear_clipboard_seconds", str(DEFAULT_CLEAR_CLIPBOARD_SECONDS), only_if_missing=True)

    def get(self, key: str, default: str = "") -> str:
        with self.database.connect() as conn:
            row = conn.execute(
                "SELECT setting_value FROM app_settings WHERE setting_key = ?",
                (key,),
            ).fetchone()
            return row["setting_value"] if row else default

    def set(self, key: str, value: str, only_if_missing: bool = False) -> None:
        with self.database.connect() as conn:
            if only_if_missing:
                exists = conn.execute(
                    "SELECT 1 FROM app_settings WHERE setting_key = ?",
                    (key,),
                ).fetchone()
                if exists:
                    return
            conn.execute(
                """
                INSERT INTO app_settings (setting_key, setting_value)
                VALUES (?, ?)
                ON CONFLICT(setting_key)
                DO UPDATE SET setting_value = excluded.setting_value
                """,
                (key, value),
            )
