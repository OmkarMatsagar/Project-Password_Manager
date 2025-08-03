import json
import os
from encryption import encrypt_data, decrypt_data

VAULT_FILE = "storage/vault_data.enc"

def save_entry(site, username, password):
    data = load_vault()
    data[site] = {"username": username, "password": password}
    encrypted = encrypt_data(json.dumps(data))
    with open(VAULT_FILE, "wb") as f:
        f.write(encrypted)

def load_vault():
    if not os.path.exists(VAULT_FILE):
        return {}
    with open(VAULT_FILE, "rb") as f:
        encrypted = f.read()
    decrypted = decrypt_data(encrypted)
    return json.loads(decrypted)

def delete_entry(site):
    data = load_vault()
    if site in data:
        del data[site]
        with open(VAULT_FILE, "wb") as f:
            f.write(encrypt_data(json.dumps(data)))
