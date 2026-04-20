import tkinter as tk
import re

# Function to check password strength
def check_strength():
    password = entry.get()
    score = 0

    # Conditions
    if len(password) >= 8:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    # Strength logic
    if score <= 2:
        result_label.config(text="Weak Password", fg="red")
    elif score == 3 or score == 4:
        result_label.config(text="Medium Password", fg="orange")
    else:
        result_label.config(text="Strong Password", fg="green")


# GUI Window
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x300")
root.config(bg="#1e1e2f")

# Title
title = tk.Label(root, text="Password Strength Checker",
                 font=("Arial", 16, "bold"),
                 bg="#1e1e2f", fg="white")
title.pack(pady=15)

# Entry Field
entry = tk.Entry(root, font=("Arial", 14), width=25, show="*")
entry.pack(pady=10)

# Check Button
check_btn = tk.Button(root, text="Check Strength",
                      font=("Arial", 12),
                      bg="#4CAF50", fg="white",
                      command=check_strength)
check_btn.pack(pady=10)

# Result Label
result_label = tk.Label(root, text="",
                        font=("Arial", 14, "bold"),
                        bg="#1e1e2f")
result_label.pack(pady=20)

# Run App
root.mainloop()