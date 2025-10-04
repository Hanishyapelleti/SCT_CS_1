import tkinter as tk
from tkinter import messagebox, font

# Caesar Cipher Function
def caesar_cipher(text, shift, mode):
    result = ""
    for char in text:
        if char.isalpha():
            ascii_offset = 65 if char.isupper() else 97
            if mode == "encrypt":
                result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
            elif mode == "decrypt":
                result += chr((ord(char) - ascii_offset - shift) % 26 + ascii_offset)
        else:
            result += char
    return result


# Encrypt Button Function
def encrypt_text():
    message = entry_message.get()
    try:
        shift = int(entry_shift.get())
    except ValueError:
        messagebox.showerror("Invalid Input", "Shift value must be a number!")
        return
    encrypted = caesar_cipher(message, shift, "encrypt")
    output_box.delete(0, tk.END)
    output_box.insert(0, encrypted)


# Decrypt Button Function
def decrypt_text():
    message = entry_message.get()
    try:
        shift = int(entry_shift.get())
    except ValueError:
        messagebox.showerror("Invalid Input", "Shift value must be a number!")
        return
    decrypted = caesar_cipher(message, shift, "decrypt")
    output_box.delete(0, tk.END)
    output_box.insert(0, decrypted)


# GUI Setup
root = tk.Tk()
root.title("Caesar Cipher Tool")
root.geometry("500x400")
root.config(bg="#2E3440")

# Custom Font
heading_font = font.Font(family="Arial", size=18, weight="bold")
label_font = font.Font(family="Arial", size=12)

# Heading
heading = tk.Label(root, text="🔐 Caesar Cipher Encryption & Decryption", 
                   font=heading_font, bg="#2E3440", fg="white")
heading.pack(pady=15)

# Frame for inputs
frame = tk.Frame(root, bg="#2E3440")
frame.pack(pady=10)

tk.Label(frame, text="Enter Message:", font=label_font, bg="#2E3440", fg="white").grid(row=0, column=0, padx=5, pady=5, sticky="w")
entry_message = tk.Entry(frame, width=40, font=("Arial", 12))
entry_message.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame, text="Enter Shift Value:", font=label_font, bg="#2E3440", fg="white").grid(row=1, column=0, padx=5, pady=5, sticky="w")
entry_shift = tk.Entry(frame, width=10, font=("Arial", 12))
entry_shift.grid(row=1, column=1, padx=5, pady=5, sticky="w")

# Buttons
btn_frame = tk.Frame(root, bg="#2E3440")
btn_frame.pack(pady=10)

encrypt_btn = tk.Button(btn_frame, text="Encrypt", command=encrypt_text, font=label_font,
                        bg="#88C0D0", fg="black", width=12)
encrypt_btn.grid(row=0, column=0, padx=10)

decrypt_btn = tk.Button(btn_frame, text="Decrypt", command=decrypt_text, font=label_font,
                        bg="#A3BE8C", fg="black", width=12)
decrypt_btn.grid(row=0, column=1, padx=10)

# Output Box
tk.Label(root, text="Result:", font=label_font, bg="#2E3440", fg="white").pack(pady=5)
output_box = tk.Entry(root, width=50, font=("Arial", 12))
output_box.pack(pady=5)

# Run App
root.mainloop()
