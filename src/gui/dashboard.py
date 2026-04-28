import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from src.gui.entry_form import EntryForm
from src.gui.generator_dialog import GeneratorDialog
from src.gui.settings_window import SettingsWindow
from src.utils.clipboard import clear_clipboard_after, copy_to_clipboard


class Dashboard(ttk.Frame):
    def __init__(self, master, app_controller):
        super().__init__(master, padding=10)
        self.app_controller = app_controller
        self.search_var = tk.StringVar()
        self._rows_by_id = {}
        self._build()
        self.refresh_entries()

    def _build(self) -> None:
        top = ttk.Frame(self)
        top.pack(fill="x")
        ttk.Entry(top, textvariable=self.search_var).pack(side="left", fill="x", expand=True)
        ttk.Button(top, text="Search", command=self.refresh_entries).pack(side="left", padx=6)
        ttk.Button(top, text="Add", command=self._add_entry).pack(side="left")
        ttk.Button(top, text="Generator", command=self._open_generator).pack(side="left", padx=6)
        ttk.Button(top, text="Settings", command=self._open_settings).pack(side="left")
        ttk.Button(top, text="Export", command=self._export_backup).pack(side="left", padx=6)
        ttk.Button(top, text="Import", command=self._import_backup).pack(side="left")
        ttk.Button(top, text="Logout", command=self.app_controller.logout).pack(side="right")

        columns = ("site", "username", "category", "updated")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=14)
        for col, heading in [
            ("site", "Site/App"),
            ("username", "Username"),
            ("category", "Category"),
            ("updated", "Updated"),
        ]:
            self.tree.heading(col, text=heading)
            self.tree.column(col, width=150, stretch=True)
        self.tree.pack(fill="both", expand=True, pady=8)

        bottom = ttk.Frame(self)
        bottom.pack(fill="x")
        ttk.Button(bottom, text="Edit", command=self._edit_entry).pack(side="left")
        ttk.Button(bottom, text="Delete", command=self._delete_entry).pack(side="left", padx=6)
        ttk.Button(bottom, text="Copy Username", command=lambda: self._copy_field("account_username")).pack(side="left")
        ttk.Button(bottom, text="Copy Password", command=lambda: self._copy_field("password")).pack(side="left", padx=6)

    def refresh_entries(self) -> None:
        entries = self.app_controller.vault_manager.list_entries(self.search_var.get().strip())
        self.tree.delete(*self.tree.get_children())
        self._rows_by_id = {}
        for entry in entries:
            iid = str(entry["id"])
            self._rows_by_id[iid] = entry
            self.tree.insert(
                "",
                "end",
                iid=iid,
                values=(entry["site_name"], entry["account_username"], entry.get("category", ""), entry["updated_at"]),
            )

    def _selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Select entry", "Please select an entry first.")
            return None
        return self._rows_by_id[selected[0]]

    def _add_entry(self) -> None:
        EntryForm(self, on_save=lambda payload: (self.app_controller.vault_manager.create_entry(payload), self.refresh_entries()))

    def _edit_entry(self) -> None:
        selected = self._selected()
        if not selected:
            return

        def save(payload):
            self.app_controller.vault_manager.update_entry(selected["id"], payload)
            self.refresh_entries()

        EntryForm(self, on_save=save, initial_data=selected)

    def _delete_entry(self) -> None:
        selected = self._selected()
        if not selected:
            return
        if messagebox.askyesno("Confirm delete", "Delete this credential?"):
            self.app_controller.vault_manager.delete_entry(selected["id"])
            self.refresh_entries()

    def _copy_field(self, field: str) -> None:
        selected = self._selected()
        if not selected:
            return
        copy_to_clipboard(selected[field])
        clear_after = int(self.app_controller.settings_repository.get("clear_clipboard_seconds", "25"))
        clear_clipboard_after(clear_after)
        messagebox.showinfo("Copied", f"{field.replace('_', ' ').title()} copied.")

    def _open_generator(self) -> None:
        GeneratorDialog(self)

    def _open_settings(self) -> None:
        SettingsWindow(self, self.app_controller.settings_repository, on_save=self.app_controller.update_auto_lock)

    def _export_backup(self) -> None:
        path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON", "*.json")])
        if path:
            self.app_controller.vault_manager.export_backup(Path(path))
            messagebox.showinfo("Export", "Backup exported.")

    def _import_backup(self) -> None:
        path = filedialog.askopenfilename(filetypes=[("JSON", "*.json")])
        if path:
            self.app_controller.vault_manager.import_backup(Path(path))
            self.refresh_entries()
            messagebox.showinfo("Import", "Backup imported.")
