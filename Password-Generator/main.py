import tkinter as tk
from tkinter import messagebox
import random
import string


# ---------------- Save Password ----------------
def save_password(password):
    with open("passwords.txt", "a") as file:
        file.write(password + "\n")


# ---------------- Generate Password ----------------
def generate_password():
    try:
        length = int(length_entry.get())

        if length < 4:
            messagebox.showerror(
                "Error",
                "Password length must be at least 4."
            )
            return

        characters = (
            string.ascii_letters +
            string.digits +
            string.punctuation
        )

        password = "".join(
            random.choice(characters)
            for _ in range(length)
        )

        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)

        # Password Strength
        if length < 8:
            strength = "Weak"
            color = "red"
        elif length < 12:
            strength = "Medium"
            color = "orange"
        else:
            strength = "Strong"
            color = "green"

        strength_label.config(
            text=f"Strength: {strength}",
            fg=color
        )

        save_password(password)

    except ValueError:
        messagebox.showerror(
            "Error",
            "Enter a valid password length."
        )


# ---------------- Copy Password ----------------
def copy_password():
    password = password_entry.get()

    if password == "":
        messagebox.showwarning(
            "Warning",
            "Generate a password first."
        )
        return

    root.clipboard_clear()
    root.clipboard_append(password)

    messagebox.showinfo(
        "Copied",
        "Password copied to clipboard!"
    )


# ---------------- Clear ----------------
def clear_fields():
    length_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)
    strength_label.config(
        text="Strength:",
        fg="black"
    )


# ---------------- Main Window ----------------
root = tk.Tk()

root.title("Random Password Generator")
root.geometry("520x420")
root.resizable(False, False)
root.configure(bg="#EAF4FC")


# ---------------- Title ----------------
title = tk.Label(
    root,
    text="Random Password Generator",
    font=("Arial", 20, "bold"),
    bg="#EAF4FC",
    fg="#1F3C88"
)
title.pack(pady=20)


# ---------------- Length ----------------
length_label = tk.Label(
    root,
    text="Password Length",
    font=("Arial", 12),
    bg="#EAF4FC"
)
length_label.pack()

length_entry = tk.Entry(
    root,
    width=20,
    font=("Arial", 12),
    justify="center"
)
length_entry.pack(pady=10)


# ---------------- Password ----------------
password_label = tk.Label(
    root,
    text="Generated Password",
    font=("Arial", 12),
    bg="#EAF4FC"
)
password_label.pack()

password_entry = tk.Entry(
    root,
    width=35,
    font=("Arial", 12),
    justify="center"
)
password_entry.pack(pady=10)


# ---------------- Strength ----------------
strength_label = tk.Label(
    root,
    text="Strength:",
    font=("Arial", 12, "bold"),
    bg="#EAF4FC"
)
strength_label.pack(pady=5)


# ---------------- Buttons ----------------
button_frame = tk.Frame(
    root,
    bg="#EAF4FC"
)
button_frame.pack(pady=15)

generate_button = tk.Button(
    button_frame,
    text="Generate",
    width=10,
    font=("Arial", 11, "bold"),
    bg="#1F3C88",
    fg="white",
    command=generate_password
)
generate_button.grid(row=0, column=0, padx=5)

copy_button = tk.Button(
    button_frame,
    text="Copy",
    width=10,
    font=("Arial", 11),
    command=copy_password
)
copy_button.grid(row=0, column=1, padx=5)

clear_button = tk.Button(
    button_frame,
    text="Clear",
    width=10,
    font=("Arial", 11),
    command=clear_fields
)
clear_button.grid(row=0, column=2, padx=5)

exit_button = tk.Button(
    button_frame,
    text="Exit",
    width=10,
    font=("Arial", 11),
    bg="red",
    fg="white",
    command=root.destroy
)
exit_button.grid(row=0, column=3, padx=5)


root.mainloop()
