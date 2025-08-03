import bcrypt
import os

MASTER_PASS_FILE = "master.hash"

def create_master_password(password):
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    with open(MASTER_PASS_FILE, "wb") as f:
        f.write(hashed)

def verify_master_password(password):
    if not os.path.exists(MASTER_PASS_FILE):
        return False
    with open(MASTER_PASS_FILE, "rb") as f:
        stored_hash = f.read()
    return bcrypt.checkpw(password.encode(), stored_hash)
