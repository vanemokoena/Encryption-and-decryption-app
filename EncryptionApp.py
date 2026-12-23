"""Password-based text encryption with AES-256-GCM."""
import base64
import hashlib
import os
from tkinter import END, WORD, Button, Entry, Label, PhotoImage, StringVar, Text, Tk, messagebox

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ITERATIONS = 600_000
MIN_PASSWORD = 8


def derive_key(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS, 32)


def encrypt_text(message, password):
    salt, nonce = os.urandom(16), os.urandom(12)
    sealed = AESGCM(derive_key(password, salt)).encrypt(nonce, message.encode("utf-8"), None)
    return base64.b64encode(salt + nonce + sealed).decode("ascii")


def decrypt_text(token, password):
    data = base64.b64decode(token.strip(), validate=True)
    salt, nonce, sealed = data[:16], data[16:28], data[28:]
    return AESGCM(derive_key(password, salt)).decrypt(nonce, sealed, None).decode("utf-8")


def run(action):
    message = box.get("1.0", "end-1c")
    password = code.get()
    if not message or not password:
        messagebox.showerror("Missing input", "Enter a message and a password.")
        return
    if action is encrypt_text and len(password) < MIN_PASSWORD:
        messagebox.showerror("Weak password", f"Use at least {MIN_PASSWORD} characters.")
        return
    try:
        result = action(message, password)
    except (ValueError, InvalidTag):
        messagebox.showerror("Failed", "Wrong password, or the text was changed or is not valid.")
        return
    output.delete("1.0", END)
    output.insert(END, result)


def reset():
    code.set("")
    box.delete("1.0", END)
    output.delete("1.0", END)


if __name__ == "__main__":
    screen = Tk()
    screen.title("PctApp")
    screen.geometry("375x510")
    icon = os.path.join(os.path.dirname(os.path.abspath(__file__)), "keys.png")
    if os.path.exists(icon):
        screen.iconphoto(False, PhotoImage(file=icon))

    Label(text="Message or encrypted text", font=("Calibri", 13)).place(x=10, y=10)
    box = Text(font=("Arial", 12), wrap=WORD, bd=0)
    box.place(x=10, y=40, width=355, height=100)
    Label(text="Password (8+ characters)", font=("Calibri", 13)).place(x=10, y=150)
    code = StringVar()
    Entry(textvariable=code, show="*", bd=0, font=("Arial", 18)).place(x=10, y=180, width=355)
    Button(text="ENCRYPT", bg="#ed3833", fg="white", bd=0,
           command=lambda: run(encrypt_text)).place(x=10, y=230, width=170, height=38)
    Button(text="DECRYPT", bg="#00bd56", fg="white", bd=0,
           command=lambda: run(decrypt_text)).place(x=195, y=230, width=170, height=38)
    Button(text="RESET", bg="#1089ff", fg="white", bd=0, command=reset).place(x=10, y=278, width=355, height=38)
    Label(text="Result", font=("Calibri", 13)).place(x=10, y=326)
    output = Text(font=("Arial", 12), wrap=WORD, bd=0)
    output.place(x=10, y=354, width=355, height=140)
    screen.mainloop()
