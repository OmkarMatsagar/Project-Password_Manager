import tkinter as tk
from vault import save_entry, load_vault, delete_entry

def run_gui():
    def save():
        site = site_entry.get()
        user = user_entry.get()
        pwd = pwd_entry.get()
        save_entry(site, user, pwd)
        status_label.config(text="Saved!")

    def show_vault():
        data = load_vault()
        output.delete(1.0, tk.END)
        for site, creds in data.items():
            output.insert(tk.END, f"{site}: {creds['username']} / {creds['password']}\n")

    root = tk.Tk()
    root.title("Password Vault")

    tk.Label(root, text="Site").grid(row=0)
    tk.Label(root, text="Username").grid(row=1)
    tk.Label(root, text="Password").grid(row=2)

    site_entry = tk.Entry(root)
    user_entry = tk.Entry(root)
    pwd_entry = tk.Entry(root, show="*")
    site_entry.grid(row=0, column=1)
    user_entry.grid(row=1, column=1)
    pwd_entry.grid(row=2, column=1)

    tk.Button(root, text="Save", command=save).grid(row=3, column=0)
    tk.Button(root, text="Show Vault", command=show_vault).grid(row=3, column=1)

    output = tk.Text(root, height=10, width=50)
    output.grid(row=4, columnspan=2)

    status_label = tk.Label(root, text="")
    status_label.grid(row=5, columnspan=2)

    root.mainloop()
