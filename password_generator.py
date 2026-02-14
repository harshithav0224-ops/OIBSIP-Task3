import tkinter as tk
from tkinter import messagebox
import random
import string

def create_password():
    value = length_input.get().strip()

    if not value.isdigit():
        messagebox.showerror("Invalid Input", "Please enter a numeric value")
        return

    size = int(value)
    if size < 6:
        messagebox.showwarning("Weak Password", "Password length should be at least 6")
        return

    chars = string.ascii_letters + string.digits + string.punctuation
    pwd = "".join(random.choice(chars) for _ in range(size))

    output_field.config(state="normal")
    output_field.delete(0, tk.END)
    output_field.insert(0, pwd)
    output_field.config(state="readonly")

def reset_fields():
    length_input.delete(0, tk.END)
    output_field.config(state="normal")
    output_field.delete(0, tk.END)
    output_field.config(state="readonly")

app = tk.Tk()
app.title("Password Generator")
app.geometry("400x300")
app.resizable(False, False)
app.configure(bg="#f8fafc")

card = tk.Frame(app, bg="skyblue", bd=2, relief="groove")
card.place(relx=0.5, rely=0.5, anchor="center", width=330, height=240)

title = tk.Label(
    card,
    text="Random Password Generator",
    font=("Segoe UI", 14, "bold"),
    bg="white",
    fg="navy"
)
title.pack(pady=15)

tk.Label(
    card,
    text="Enter Password Length",
    font=("Segoe UI", 10),
    bg="white",
    fg="black").pack()

length_input = tk.Entry(
    card,
    font=("Segoe UI", 12),
    width=18,
    justify="center",
    bg="#e2e8f0",
    bd=0
)
length_input.pack(pady=8, ipady=5)

tk.Button(
    card,
    text="Generate Password",
    bg="green",
    fg="white",
    font=("Segoe UI", 10, "bold"),
    width=20,
    command=create_password
).pack(pady=8)

output_field = tk.Entry(
    card,
    font=("Consolas", 11),
    justify="center",
    bg="#f1f5f9",
    fg="#020617",
    bd=0,
    state="readonly",
    width=28
)
output_field.pack(ipady=6, pady=6)

tk.Button(
    card,
    text="Reset",
    bg="#64748b",
    fg="white",
    font=("Segoe UI", 9),
    width=10,
    command=reset_fields
).pack(pady=5)

app.mainloop()
