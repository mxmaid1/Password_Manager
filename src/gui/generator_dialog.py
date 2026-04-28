import tkinter as tk
from tkinter import messagebox, ttk

from src.core.password_generator import generate_password
from src.utils.clipboard import copy_to_clipboard


class GeneratorDialog(tk.Toplevel):
    def __init__(self, master, on_use=None):
        super().__init__(master)
        self.title("Password Generator")
        self.resizable(False, False)
        self.on_use = on_use

        self.length = tk.IntVar(value=16)
        self.use_upper = tk.BooleanVar(value=True)
        self.use_lower = tk.BooleanVar(value=True)
        self.use_digits = tk.BooleanVar(value=True)
        self.use_symbols = tk.BooleanVar(value=True)
        self.output = tk.StringVar(value="")

        frm = ttk.Frame(self, padding=14)
        frm.pack(fill="both", expand=True)

        ttk.Label(frm, text="Length").grid(row=0, column=0, sticky="w")
        ttk.Spinbox(frm, from_=8, to=64, textvariable=self.length).grid(row=0, column=1, sticky="ew")
        ttk.Checkbutton(frm, text="Uppercase", variable=self.use_upper).grid(row=1, column=0, sticky="w")
        ttk.Checkbutton(frm, text="Lowercase", variable=self.use_lower).grid(row=1, column=1, sticky="w")
        ttk.Checkbutton(frm, text="Numbers", variable=self.use_digits).grid(row=2, column=0, sticky="w")
        ttk.Checkbutton(frm, text="Symbols", variable=self.use_symbols).grid(row=2, column=1, sticky="w")
        ttk.Button(frm, text="Generate", command=self._generate).grid(row=3, column=0, columnspan=2, sticky="ew", pady=(6, 0))
        ttk.Entry(frm, textvariable=self.output).grid(row=4, column=0, columnspan=2, sticky="ew", pady=(6, 0))
        ttk.Button(frm, text="Copy", command=self._copy).grid(row=5, column=0, sticky="ew", pady=(6, 0))
        ttk.Button(frm, text="Use this password", command=self._use).grid(row=5, column=1, sticky="ew", pady=(6, 0))
        frm.columnconfigure(1, weight=1)

        self._generate()

    def _generate(self) -> None:
        try:
            self.output.set(
                generate_password(
                    length=self.length.get(),
                    use_upper=self.use_upper.get(),
                    use_lower=self.use_lower.get(),
                    use_digits=self.use_digits.get(),
                    use_symbols=self.use_symbols.get(),
                )
            )
        except ValueError as exc:
            messagebox.showerror("Generator", str(exc))

    def _copy(self) -> None:
        copy_to_clipboard(self.output.get())
        messagebox.showinfo("Copied", "Password copied to clipboard.")

    def _use(self) -> None:
        if self.on_use:
            self.on_use(self.output.get())
        self.destroy()
