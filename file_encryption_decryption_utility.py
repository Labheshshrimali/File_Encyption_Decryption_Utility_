# -----------------------------------------------------
# File: file_encryption_decryption_utility.py
# Author: Labhesh Shrimali
# Project: File Encryption and Decryption Utility
# Subject: Operating System Project
# -----------------------------------------------------

import os
from cryptography.fernet import Fernet

# ---------- Step 1: Generate and Save Key ----------
def generate_key():
    """Generate a new encryption key and save it to a file."""
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    print("\n✅ Encryption key generated and saved as 'secret.key'.")

# ---------- Step 2: Load Existing Key ----------
def load_key():
    """Load the existing encryption key."""
    if not os.path.exists("secret.key"):
        print("⚠️ No key found! Please generate a key first.")
        return None
    with open("secret.key", "rb") as key_file:
        return key_file.read()

# ---------- Step 3: Encrypt a File ----------
def encrypt_file():
    """Encrypt a file provided by the user."""
    key = load_key()
    if key is None:
        return
    filename = input("Enter the filename to encrypt (with extension): ").strip()
    if not os.path.exists(filename):
        print("❌ File not found!")
        return

    fernet = Fernet(key)
    with open(filename, "rb") as file:
        original_data = file.read()

    encrypted_data = fernet.encrypt(original_data)
    with open(filename, "wb") as encrypted_file:
        encrypted_file.write(encrypted_data)

    print(f"🔒 File '{filename}' encrypted successfully.")

# ---------- Step 4: Decrypt a File ----------
def decrypt_file():
    """Decrypt a file provided by the user."""
    key = load_key()
    if key is None:
        return
    filename = input("Enter the filename to decrypt (with extension): ").strip()
    if not os.path.exists(filename):
        print("❌ File not found!")
        return

    fernet = Fernet(key)
    with open(filename, "rb") as encrypted_file:
        encrypted_data = encrypted_file.read()

    try:
        decrypted_data = fernet.decrypt(encrypted_data)
    except Exception:
        print("❌ Decryption failed! Wrong key or corrupted file.")
        return

    with open(filename, "wb") as decrypted_file:
        decrypted_file.write(decrypted_data)

    print(f"🔓 File '{filename}' decrypted successfully.")

# ---------- Step 5: Menu ----------
def main():
    while True:
        print("\n📂 FILE ENCRYPTION & DECRYPTION UTILITY")
        print("--------------------------------------")
        print("1. Generate Key")
        print("2. Encrypt File")
        print("3. Decrypt File")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            generate_key()
        elif choice == "2":
            encrypt_file()
        elif choice == "3":
            decrypt_file()
        elif choice == "4":
            print("👋 Exiting program...")
            break
        else:
            print("⚠️ Invalid choice! Please try again.")

# ---------- Run Program ----------
if __name__ == "__main__":
    print("✅ Program started successfully!")
    main()
