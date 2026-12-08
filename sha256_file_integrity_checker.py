"""Select two files and calculate their SHA-256 hashes."""

from __future__ import annotations

import hashlib
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

CHUNK_SIZE = 1024 * 1024


def sha256_file(path: str | Path) -> str:
    """Calculate a file's SHA-256 digest without loading the whole file into memory."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as file:
        for chunk in iter(lambda: file.read(CHUNK_SIZE), b""):
            digest.update(chunk)
    return digest.hexdigest()


class IntegrityChecker(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Two-File SHA-256 Checker")
        self.geometry("760x390")
        self.minsize(650, 350)
        self.configure(padx=20, pady=18)

        ttk.Label(self, text="Compare Two Files", font=("Segoe UI", 18, "bold")).pack(anchor="w")
        ttk.Label(
            self,
            text="Choose two files to calculate and compare their SHA-256 hashes.",
            foreground="#555",
        ).pack(anchor="w", pady=(3, 16))

        self.paths = [tk.StringVar(), tk.StringVar()]
        self.hashes = [tk.StringVar(value="Select a file, then calculate hashes."),
                       tk.StringVar(value="Select a file, then calculate hashes.")]
        for index in range(2):
            self._file_card(index)

        ttk.Button(self, text="Calculate both SHA-256 hashes", command=self.calculate).pack(
            anchor="e", pady=(15, 10)
        )
        self.result = tk.StringVar(value="Ready")
        ttk.Separator(self).pack(fill="x", pady=(3, 10))
        ttk.Label(self, textvariable=self.result, font=("Segoe UI", 10, "bold"), wraplength=700).pack(anchor="w")

    def _file_card(self, index: int) -> None:
        card = ttk.LabelFrame(self, text=f"File {index + 1}", padding=11)
        card.pack(fill="x", pady=5)
        row = ttk.Frame(card)
        row.pack(fill="x")
        ttk.Entry(row, textvariable=self.paths[index]).pack(side="left", fill="x", expand=True)
        ttk.Button(row, text="Choose file…", command=lambda: self.choose_file(index)).pack(side="left", padx=(8, 0))
        ttk.Label(card, text="SHA-256").pack(anchor="w", pady=(8, 2))
        ttk.Entry(card, textvariable=self.hashes[index], state="readonly").pack(fill="x")

    def choose_file(self, index: int) -> None:
        path = filedialog.askopenfilename(title=f"Choose file {index + 1}")
        if path:
            self.paths[index].set(path)
            self.hashes[index].set("Click ‘Calculate both SHA-256 hashes’ to calculate.")
            self.result.set("Two files selected" if all(item.get() for item in self.paths) else "Choose the second file")

    def calculate(self) -> None:
        paths = [item.get().strip() for item in self.paths]
        if not all(paths):
            messagebox.showinfo("Select two files", "Choose both files before calculating their hashes.")
            return
        try:
            values = [sha256_file(path) for path in paths]
        except OSError as exc:
            messagebox.showerror("Could not read file", str(exc))
            self.result.set("Hash calculation failed.")
            return
        for variable, digest in zip(self.hashes, values):
            variable.set(digest)
        if values[0] == values[1]:
            self.result.set("MATCH — both files have the same hash and contents.")
        else:
            self.result.set("DIFFERENT — the hashes differ, so the files have different contents.")


if __name__ == "__main__":
    IntegrityChecker().mainloop()
