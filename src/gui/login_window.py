import tkinter as tk
from tkinter import messagebox, ttk


class LoginWindow(ttk.Frame):
    def __init__(self, master, app_controller):
        super().__init__(master, padding=16)
        self.app_controller = app_controller
        self.username_var = tk.StringVar(value="master")
        self.password_var = tk.StringVar()
        self.confirm_var = tk.StringVar()
        self.show_password_var = tk.BooleanVar(value=False)
        self.is_setup_mode = not app_controller.auth_service.has_any_account()
        self._render()

    def _render(self) -> None:
        for child in self.winfo_children():
            child.destroy()

        title = "Create Master Account" if self.is_setup_mode else "Login to Vault"
        ttk.Label(self, text=title, font=("Segoe UI", 15, "bold")).grid(row=0, column=0, columnspan=2, pady=(0, 10))
        ttk.Label(self, text="Username").grid(row=1, column=0, sticky="w")
        ttk.Entry(self, textvariable=self.username_var).grid(row=1, column=1, sticky="ew", pady=3)
        ttk.Label(self, text="Master Password").grid(row=2, column=0, sticky="w")
        ttk.Entry(self, textvariable=self.password_var, show="*").grid(row=2, column=1, sticky="ew", pady=3)

        if self.is_setup_mode:
            ttk.Label(self, text="Confirm Password").grid(row=3, column=0, sticky="w")
            ttk.Entry(self, textvariable=self.confirm_var, show="*").grid(row=3, column=1, sticky="ew", pady=3)
            submit = ttk.Button(self, text="Create Account", command=self._submit_setup)
            submit.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(10, 0))
        else:
            submit = ttk.Button(self, text="Login", command=self._submit_login)
            submit.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(10, 0))

        self.columnconfigure(1, weight=1)

    def _submit_setup(self) -> None:
        try:
            self.app_controller.auth_service.create_master_account(
                self.username_var.get(),
                self.password_var.get(),
                self.confirm_var.get(),
            )
            messagebox.showinfo("Success", "Master account created. Please log in.")
            self.is_setup_mode = False
            self.password_var.set("")
            self.confirm_var.set("")
            self._render()
        except ValueError as exc:
            messagebox.showerror("Setup failed", str(exc))

    def _submit_login(self) -> None:
        try:
            self.app_controller.login(self.username_var.get(), self.password_var.get())
        except ValueError as exc:
            messagebox.showerror("Login failed", str(exc))
