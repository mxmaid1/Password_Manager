import tkinter as tk

from src.core.auth import AuthService
from src.core.inactivity_lock import InactivityLock
from src.core.vault_manager import VaultManager
from src.data.database import Database
from src.data.repository import UserRepository, VaultRepository
from src.data.settings_repository import SettingsRepository
from src.gui.dashboard import Dashboard
from src.gui.login_window import LoginWindow
from src.security.encryption import EncryptionService
from src.utils.constants import APP_TITLE, DATABASE_PATH, DEFAULT_AUTO_LOCK_SECONDS


class PasswordManagerApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("900x540")
        self.root.bind_all("<Any-KeyPress>", lambda _e: self._record_activity())
        self.root.bind_all("<Any-Button>", lambda _e: self._record_activity())

        self.database = Database(DATABASE_PATH)
        self.user_repository = UserRepository(self.database)
        self.vault_repository = VaultRepository(self.database)
        self.settings_repository = SettingsRepository(self.database)
        self.auth_service = AuthService(self.user_repository)

        self.current_frame = None
        self.vault_manager = None
        self.inactivity_lock = InactivityLock(DEFAULT_AUTO_LOCK_SECONDS)

        self.show_login()
        self._check_idle_timer()

    def show_login(self) -> None:
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = LoginWindow(self.root, app_controller=self)
        self.current_frame.pack(fill="both", expand=True)

    def login(self, username: str, password: str) -> None:
        key = self.auth_service.login(username, password)
        self.vault_manager = VaultManager(self.vault_repository, EncryptionService(key))
        self.update_auto_lock(int(self.settings_repository.get("auto_lock_seconds", "300")))
        self._record_activity()
        self.show_dashboard()

    def show_dashboard(self) -> None:
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = Dashboard(self.root, app_controller=self)
        self.current_frame.pack(fill="both", expand=True)

    def logout(self) -> None:
        self.vault_manager = None
        self.show_login()

    def update_auto_lock(self, seconds: int) -> None:
        self.inactivity_lock.timeout_seconds = seconds
        self._record_activity()

    def _record_activity(self) -> None:
        self.inactivity_lock.ping()

    def _check_idle_timer(self) -> None:
        if self.vault_manager and self.inactivity_lock.is_expired():
            self.logout()
        self.root.after(1500, self._check_idle_timer)


def main() -> None:
    root = tk.Tk()
    PasswordManagerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
