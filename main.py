from auth import verify_master_password, create_master_password
from encryption import generate_key
from ui import run_gui
import os

if not os.path.exists("key.key"):
    print("First-time setup. Create a master password.")
    pwd = input("Set master password: ")
    create_master_password(pwd)
    generate_key()
    print("Setup complete. Restart the program.")
else:
    pwd = input("Enter master password: ")
    if verify_master_password(pwd):
        run_gui()
    else:
        print("Wrong password. Exiting.")
