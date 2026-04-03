# 🛡️ Python Ransomware Simulator

A simple yet effective Ransomware Simulator built with Python for **Cybersecurity Education** and **Cryptography** learning. This project demonstrates how symmetric encryption (AES-128 via Fernet) can be used to lock and unlock files.

## ⚠️ Disclaimer
**This project is for EDUCATIONAL PURPOSES ONLY.** Do not use this script on any computer or files without explicit permission. The author is not responsible for any misuse or damage caused by this program.

---

## 🚀 Features
- **Key Management:** Automatically generates and manages a `key.txt` file.
- **Symmetric Encryption:** Uses the `cryptography` library for high-level security.
- **File Targeting:** Allows you to encrypt/decrypt specific files in the current directory.
- **Smart Checks:** Built-in logic to check if a key already exists before creating a new one.
- **Safety First:** Adds a `.locked` extension to encrypted files to prevent accidental overwrites.

## 🛠️ Technical Stack
- **Language:** Python 3.x
- **Library:** `cryptography` (Fernet)
- **Modules:** `os`, `pathlib`

