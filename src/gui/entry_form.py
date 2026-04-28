import tkinter as tk
from tkinter import messagebox, ttk

from src.gui.generator_dialog import GeneratorDialog


class EntryForm(tk.Toplevel):
    def __init__(self, master, on_save, initial_data=None):
        super().__init__(master)
        self.title("Entry Form")
        self.resizable(False, False)
        self.on_save = on_save
        self.initial_data = initial_data or {}

        self.site_name = tk.StringVar(value=self.initial_data.get("site_name", ""))
        self.site_url = tk.StringVar(value=self.initial_data.get("site_url", ""))
        self.account_username = tk.StringVar(value=self.initial_data.get("account_username", ""))
        self.password = tk.StringVar(value=self.initial_data.get("password", ""))
        self.category = tk.StringVar(value=self.initial_data.get("category", "General"))

        frm = ttk.Frame(self, padding=14)
        frm.pack(fill="both", expand=True)

        labels = ["Site/App", "URL", "Account Username", "Password", "Category"]
        for i, text in enumerate(labels):
            ttk.Label(frm, text=text).grid(row=i, column=0, sticky="w", pady=3)

        ttk.Entry(frm, textvariable=self.site_name).grid(row=0, column=1, sticky="ew")
        ttk.Entry(frm, textvariable=self.site_url).grid(row=1, column=1, sticky="ew")
        ttk.Entry(frm, textvariable=self.account_username).grid(row=2, column=1, sticky="ew")
        ttk.Entry(frm, textvariable=self.password, show="*").grid(row=3, column=1, sticky="ew")
        ttk.Combobox(frm, textvariable=self.category, values=["General", "Social", "Banking", "Education", "Work"]).grid(
            row=4, column=1, sticky="ew"
        )

        ttk.Label(frm, text="Notes").grid(row=5, column=0, sticky="nw", pady=3)
        self.notes = tk.Text(frm, width=34, height=5)
        self.notes.grid(row=5, column=1, sticky="ew")
        self.notes.insert("1.0", self.initial_data.get("notes", ""))

        ttk.Button(frm, text="Generate", command=self._open_generator).grid(row=6, column=0, pady=(8, 0))
        ttk.Button(frm, text="Save", command=self._save).grid(row=6, column=1, sticky="ew", pady=(8, 0))
        frm.columnconfigure(1, weight=1)

    def _open_generator(self) -> None:
        GeneratorDialog(self, on_use=lambda value: self.password.set(value))

    def _save(self) -> None:
        payload = {
            "site_name": self.site_name.get(),
            "site_url": self.site_url.get(),
            "account_username": self.account_username.get(),
            "password": self.password.get(),
            "category": self.category.get(),
            "notes": self.notes.get("1.0", "end").strip(),
        }
        try:
            self.on_save(payload)
            self.destroy()
        except ValueError as exc:
            messagebox.showerror("Validation", str(exc))
