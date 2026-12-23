# 🔐 Encryption and Decryption App

A Python and Tkinter app that encrypts text with a password you choose.

## Run it
```bash
pip install -r requirements.txt
python EncryptionApp.py
```

## How it protects text
- AES-256-GCM, which also detects if the encrypted text was changed
- The key is derived from your password with PBKDF2-SHA256 (600,000 iterations)
- A new random salt and nonce for every message
- No password is stored in the code

This is a learning project and has not been security audited. Its strength depends on your password, and a forgotten password cannot be recovered.
