# Nama: Lalu Ahmad Purwadi
# NIM: F1D02310115
# Kelas: C

# Tugas 3: Form Login
# Week2-Tugas3.py

import tkinter as tk
from tkinter import font as tkfont

class FormLogin:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.geometry("440x480")
        self.root.resizable(False, False)
        self.root.configure(bg='#f0f0f0')

        self.username_var   = tk.StringVar()
        self.password_var   = tk.StringVar()
        self.show_pass_var  = tk.BooleanVar(value=False)

        self.setup_ui()

    def setup_ui(self):
        # ── Outer canvas (light grey bg) ────────────────────────────────────
        canvas = tk.Canvas(self.root, bg='#f0f0f0', highlightthickness=0)
        canvas.pack(fill=tk.BOTH, expand=True)

        # ── White card ───────────────────────────────────────────────────────
        card = tk.Frame(canvas, bg='white',
                        highlightbackground='#d0d0d0', highlightthickness=1)
        card.place(relx=0.5, rely=0.5, anchor='center', width=380, height=430)

        # ── Purple header banner ─────────────────────────────────────────────
        header = tk.Frame(card, bg='#8B2FC9', height=60)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        tk.Label(header, text="LOGIN",
                 font=("Segoe UI", 18, "bold"),
                 bg='#8B2FC9', fg='white').pack(expand=True)

        # ── Form area ────────────────────────────────────────────────────────
        form = tk.Frame(card, bg='white', padx=28, pady=20)
        form.pack(fill=tk.BOTH, expand=True)

        # Username
        tk.Label(form, text="Username:",
                 font=("Segoe UI", 10), bg='white', fg='#333').pack(anchor='w')
        self.username_entry = tk.Entry(form, textvariable=self.username_var,
                                       font=("Segoe UI", 11),
                                       relief='solid', bd=1,
                                       bg='white', fg='#111',
                                       highlightbackground='#ccc',
                                       highlightthickness=1)
        self.username_entry.pack(fill=tk.X, ipady=7, pady=(3, 14))

        # Password
        tk.Label(form, text="Password:",
                 font=("Segoe UI", 10), bg='white', fg='#333').pack(anchor='w')
        self.password_entry = tk.Entry(form, textvariable=self.password_var,
                                        font=("Segoe UI", 11),
                                        relief='solid', bd=1,
                                        bg='white', fg='#111',
                                        highlightbackground='#ccc',
                                        highlightthickness=1,
                                        show='●')
        self.password_entry.pack(fill=tk.X, ipady=7, pady=(3, 10))

        # Checkbox Tampilkan Password
        chk_frame = tk.Frame(form, bg='white')
        chk_frame.pack(anchor='w', pady=(0, 16))
        self.show_chk = tk.Checkbutton(chk_frame,
                                        text="Tampilkan Password",
                                        variable=self.show_pass_var,
                                        font=("Segoe UI", 10),
                                        bg='white', fg='#333',
                                        activebackground='white',
                                        command=self.toggle_password,
                                        cursor='hand2')
        self.show_chk.pack(side=tk.LEFT)

        # Buttons
        btn_frame = tk.Frame(form, bg='white')
        btn_frame.pack(fill=tk.X, pady=(0, 14))

        tk.Button(btn_frame, text="Login",
                  font=("Segoe UI", 11, "bold"),
                  bg='#28a745', fg='white',
                  activebackground='#218838', activeforeground='white',
                  relief='flat', bd=0, padx=28, pady=9, cursor='hand2',
                  command=self.do_login).pack(side=tk.LEFT, padx=(0, 10))

        tk.Button(btn_frame, text="Reset",
                  font=("Segoe UI", 11, "bold"),
                  bg='#6c757d', fg='white',
                  activebackground='#545b62', activeforeground='white',
                  relief='flat', bd=0, padx=28, pady=9, cursor='hand2',
                  command=self.reset_form).pack(side=tk.LEFT)

        # ── Status message card (hidden by default) ──────────────────────────
        self.msg_card = tk.Frame(form, highlightthickness=3)
        self.msg_label = tk.Label(self.msg_card,
                                   text="",
                                   font=("Segoe UI", 10),
                                   justify=tk.LEFT, anchor='w',
                                   wraplength=290,
                                   padx=12, pady=10)
        self.msg_label.pack(fill=tk.BOTH, expand=True)

    # ── Toggle password visibility ───────────────────────────────────────────
    def toggle_password(self):
        if self.show_pass_var.get():
            self.password_entry.config(show='')
        else:
            self.password_entry.config(show='●')

    # ── Login logic ──────────────────────────────────────────────────────────
    def do_login(self):
        username = self.username_var.get().strip()
        password = self.password_var.get()

        if not username or not password:
            self._show_message("Username dan password harus diisi!", success=False)
            return

        if username == "admin" and password == "12345":
            # Success — green fields
            self.username_entry.config(bg='#edf7ed', highlightbackground='#28a745')
            self.password_entry.config(bg='#edf7ed', highlightbackground='#28a745')
            self._show_message(f"Login berhasil! Selamat datang, {username}.", success=True)
        else:
            # Fail — red fields
            self.username_entry.config(bg='white', highlightbackground='#dc3545')
            self.password_entry.config(bg='white', highlightbackground='#dc3545')
            self._show_message("Login gagal! Username atau password salah.", success=False)

    def _show_message(self, text, success: bool):
        if success:
            bg   = '#d4edda'
            fg   = '#155724'
            border = '#28a745'
        else:
            bg   = '#f8d7da'
            fg   = '#721c24'
            border = '#dc3545'

        self.msg_card.config(bg=bg, highlightbackground=border)
        self.msg_label.config(text=text, bg=bg, fg=fg)
        self.msg_card.pack(fill=tk.X)

    # ── Reset ────────────────────────────────────────────────────────────────
    def reset_form(self):
        self.username_var.set("")
        self.password_var.set("")
        self.show_pass_var.set(False)
        self.password_entry.config(show='●')

        # Restore default entry styling
        self.username_entry.config(bg='white', highlightbackground='#ccc')
        self.password_entry.config(bg='white', highlightbackground='#ccc')

        # Hide message card
        self.msg_card.pack_forget()
        self.msg_label.config(text="")


def main():
    root = tk.Tk()
    FormLogin(root)
    root.mainloop()


if __name__ == "__main__":
    main()