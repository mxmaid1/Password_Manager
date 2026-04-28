import tkinter as tk
from tkinter import messagebox, ttk


class SettingsWindow(tk.Toplevel):
    def __init__(self, master, settings_repository, on_save):
        super().__init__(master)
        self.title("Settings")
        self.resizable(False, False)
        self.settings_repository = settings_repository
        self.on_save = on_save

        self.auto_lock = tk.StringVar(value=settings_repository.get("auto_lock_seconds", "300"))
        self.clear_clipboard = tk.StringVar(value=settings_repository.get("clear_clipboard_seconds", "25"))

        frm = ttk.Frame(self, padding=14)
        frm.pack(fill="both", expand=True)
        ttk.Label(frm, text="Auto-lock timeout (seconds)").grid(row=0, column=0, sticky="w")
        ttk.Entry(frm, textvariable=self.auto_lock).grid(row=0, column=1, sticky="ew", pady=4)
        ttk.Label(frm, text="Clear clipboard after (seconds)").grid(row=1, column=0, sticky="w")
        ttk.Entry(frm, textvariable=self.clear_clipboard).grid(row=1, column=1, sticky="ew", pady=4)
        ttk.Button(frm, text="Save", command=self._save).grid(row=2, column=0, columnspan=2, sticky="ew", pady=(8, 0))
        frm.columnconfigure(1, weight=1)

    def _save(self) -> None:
        try:
            auto_lock = int(self.auto_lock.get())
            clear_clipboard = int(self.clear_clipboard.get())
            if auto_lock < 30 or clear_clipboard < 5:
                raise ValueError("Use sensible values: auto-lock >= 30 and clipboard >= 5.")
            self.settings_repository.set("auto_lock_seconds", str(auto_lock))
            self.settings_repository.set("clear_clipboard_seconds", str(clear_clipboard))
            self.on_save(auto_lock)
            messagebox.showinfo("Saved", "Settings updated.")
            self.destroy()
        except ValueError as exc:
            messagebox.showerror("Settings error", str(exc))
