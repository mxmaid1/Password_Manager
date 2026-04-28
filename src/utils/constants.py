from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATABASE_PATH = BASE_DIR / "database" / "vault.db"
DEFAULT_AUTO_LOCK_SECONDS = 300
DEFAULT_CLEAR_CLIPBOARD_SECONDS = 25
APP_TITLE = "LockPass Auditor"
