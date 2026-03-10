# Nama: Lalu Ahmad Purwadi
# NIM: F1D02310115
# Kelas: C

# Tugas 1: Form Biodata Mahasiswa
# Week2-Tugas1.py

import tkinter as tk
from tkinter import ttk, messagebox

class FormBiodata:
    def __init__(self, root):
        self.root = root
        self.root.title("Form Biodata Mahasiswa")
        self.root.geometry("460x620")
        self.root.resizable(False, False)
        self.root.configure(bg='#f0f4f0')

        self.nama_var = tk.StringVar()
        self.nim_var  = tk.StringVar()
        self.kelas_var = tk.StringVar()
        self.jk_var   = tk.StringVar(value="Laki-laki")

        self.setup_ui()

    def setup_ui(self):
        # Outer canvas for centering
        canvas = tk.Canvas(self.root, bg='#f0f4f0', highlightthickness=0)
        canvas.pack(fill=tk.BOTH, expand=True)

        # White card
        card = tk.Frame(canvas, bg='white',
                        highlightbackground='#c8d8c8', highlightthickness=1)
        card.place(relx=0.5, rely=0.5, anchor='center', width=400, height=570)

        inner = tk.Frame(card, bg='white', padx=28, pady=24)
        inner.pack(fill=tk.BOTH, expand=True)

        # Title
        tk.Label(inner, text="Form Biodata Mahasiswa",
                 font=("Segoe UI", 15, "bold"),
                 bg='white', fg='#1a1a1a').pack(anchor='w', pady=(0, 18))

        # Helper: create labelled entry field
        def labeled_entry(parent, label_text, placeholder=None):
            tk.Label(parent, text=label_text,
                     font=("Segoe UI", 9), bg='white', fg='#444').pack(anchor='w')
            ent = tk.Entry(parent, font=("Segoe UI", 10),
                           relief='solid', bd=1,
                           bg='#edf7ed', fg='#111',
                           highlightbackground='#a8d5a2',
                           highlightthickness=1,
                           insertbackground='#333')
            ent.pack(fill=tk.X, ipady=6, pady=(3, 12))
            if placeholder:
                self._set_placeholder(ent, placeholder)
            return ent

        self.nama_entry  = labeled_entry(inner, "Nama Lengkap:")
        self.nim_entry   = labeled_entry(inner, "NIM:",   "Masukkan NIM")
        self.kelas_entry = labeled_entry(inner, "Kelas:", "Contoh: TI-2A")

        # Jenis Kelamin label + combobox
        tk.Label(inner, text="Jenis Kelamin:",
                 font=("Segoe UI", 9), bg='white', fg='#444').pack(anchor='w')

        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Custom.TCombobox",
                        fieldbackground='#edf7ed',
                        background='#edf7ed',
                        foreground='#111',
                        bordercolor='#a8d5a2',
                        arrowcolor='#555',
                        padding=6)
        style.map("Custom.TCombobox",
                  fieldbackground=[('readonly', '#edf7ed')],
                  selectbackground=[('readonly', '#edf7ed')],
                  selectforeground=[('readonly', '#111')])

        self.jk_combo = ttk.Combobox(inner, textvariable=self.jk_var,
                                     values=["Laki-laki", "Perempuan"],
                                     font=("Segoe UI", 10),
                                     state="readonly",
                                     style="Custom.TCombobox")
        self.jk_combo.pack(fill=tk.X, pady=(3, 16))

        # Buttons
        btn_frame = tk.Frame(inner, bg='white')
        btn_frame.pack(fill=tk.X, pady=(0, 18))

        tk.Button(btn_frame, text="Tampilkan",
                  font=("Segoe UI", 10, "bold"),
                  bg='#4a90d9', fg='white',
                  activebackground='#357abd', activeforeground='white',
                  relief='flat', bd=0, padx=20, pady=8, cursor='hand2',
                  command=self.tampilkan_data).pack(side=tk.LEFT, padx=(0, 8))

        tk.Button(btn_frame, text="Reset",
                  font=("Segoe UI", 10, "bold"),
                  bg='#8e9ba0', fg='white',
                  activebackground='#6f7d82', activeforeground='white',
                  relief='flat', bd=0, padx=20, pady=8, cursor='hand2',
                  command=self.reset_form).pack(side=tk.LEFT)

        # Result card (hidden by default)
        self.result_card = tk.Frame(inner, bg='#d4edda',
                                    highlightbackground='#28a745',
                                    highlightthickness=2)

        tk.Label(self.result_card, text="DATA BIODATA",
                 font=("Segoe UI", 10, "bold"),
                 bg='#d4edda', fg='#155724').pack(anchor='w', padx=14, pady=(10, 6))

        self.hasil_label = tk.Label(self.result_card, text="",
                                    font=("Segoe UI", 10),
                                    justify=tk.LEFT, anchor='nw',
                                    bg='#d4edda', fg='#155724')
        self.hasil_label.pack(anchor='w', padx=14, pady=(0, 12))

    def _set_placeholder(self, entry, placeholder):
        entry.insert(0, placeholder)
        entry.config(fg='#aaa')

        def on_focus_in(e):
            if entry.get() == placeholder:
                entry.delete(0, tk.END)
                entry.config(fg='#111')

        def on_focus_out(e):
            if entry.get() == "":
                entry.insert(0, placeholder)
                entry.config(fg='#aaa')

        entry.bind('<FocusIn>',  on_focus_in)
        entry.bind('<FocusOut>', on_focus_out)

    def _get_value(self, entry, placeholder=""):
        val = entry.get().strip()
        return "" if val == placeholder else val

    def validate_input(self):
        checks = [
            (self._get_value(self.nama_entry),                     "Nama Lengkap harus diisi!"),
            (self._get_value(self.nim_entry,   "Masukkan NIM"),     "NIM harus diisi!"),
            (self._get_value(self.kelas_entry, "Contoh: TI-2A"),    "Kelas harus diisi!"),
            (self.jk_var.get(),                                    "Jenis Kelamin harus dipilih!"),
        ]
        for value, msg in checks:
            if not value:
                messagebox.showerror("Validasi", msg)
                return False
        return True

    def tampilkan_data(self):
        if not self.validate_input():
            return
        nama  = self._get_value(self.nama_entry)
        nim   = self._get_value(self.nim_entry,   "Masukkan NIM")
        kelas = self._get_value(self.kelas_entry, "Contoh: TI-2A")
        jk    = self.jk_var.get()

        self.hasil_label.config(
            text=f"Nama: {nama}\nNIM: {nim}\nKelas: {kelas}\nJenis Kelamin: {jk}")
        self.result_card.pack(fill=tk.X)

    def reset_form(self):
        self.nama_entry.delete(0, tk.END)
        self.nama_entry.config(fg='#111')

        self.nim_entry.delete(0, tk.END)
        self.nim_entry.insert(0, "Masukkan NIM")
        self.nim_entry.config(fg='#aaa')

        self.kelas_entry.delete(0, tk.END)
        self.kelas_entry.insert(0, "Contoh: TI-2A")
        self.kelas_entry.config(fg='#aaa')

        self.jk_var.set("Laki-laki")
        self.result_card.pack_forget()
        self.hasil_label.config(text="")


def main():
    root = tk.Tk()
    FormBiodata(root)
    root.mainloop()


if __name__ == "__main__":
    main()