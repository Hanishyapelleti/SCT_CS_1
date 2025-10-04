# 🔐 Caesar Cipher Tool

This is a simple graphical user interface (GUI) application for encrypting and decrypting messages using the **Caesar Cipher** algorithm. The tool is built with **Python** and the **Tkinter** library.

## ✨ Features

* **Encryption:** Convert plaintext messages into ciphertext.
* **Decryption:** Convert ciphertext back into the original plaintext.
* **Custom Shift:** Allows the user to specify any integer shift value (key) for the cipher.
* **Input Validation:** Ensures the shift value is a valid number.
* **Case Preservation:** Maintains the original capitalization of letters (e.g., 'A' remains uppercase).
* **Non-Alphabetic Character Handling:** Ignores and preserves non-letter characters (like spaces, numbers, and punctuation).

---

## 💻 Installation and Setup

### Prerequisites

You need **Python 3.x** installed on your system. Tkinter is typically included with standard Python installations.

### Running the Application

1.  **Save the code:** Save the provided Python code as a file named `p1.py` (or any other name, like `caesar_cipher_tool.py`).
2.  **Run from the command line:** Open your terminal or command prompt, navigate to the directory where you saved the file, and execute:

    ```bash
    python p1.py
    ```

---

## 💡 How to Use

The application window will open with three main fields:

1.  **Enter Message:** The text you want to encrypt or decrypt.
2.  **Enter Shift Value:** The numerical key for the cipher (e.g., a shift of `3` means 'A' becomes 'D').
3.  **Result:** The output field where the encrypted or decrypted text will appear.

### **Encryption**

1.  Enter your **plaintext message** in the "Enter Message" box (e.g., `HELLO WORLD`).
2.  Enter the desired **shift value** in the "Enter Shift Value" box (e.g., `3`).
3.  Click the **"Encrypt"** button.
4.  The ciphertext (`KHOOR ZRUOG`) will appear in the "Result" box.

### **Decryption**

1.  Enter your **ciphertext message** in the "Enter Message" box (e.g., `KHOOR ZRUOG`).
2.  Enter the **same shift value** that was used for encryption (e.g., `3`).
3.  Click the **"Decrypt"** button.
4.  The original plaintext (`HELLO WORLD`) will appear in the "Result" box.

---

## ⚙️ Code Structure

The program is organized into clear functional components:

* `caesar_cipher(text, shift, mode)`: The core logic function that performs the letter-by-letter substitution based on the shift and mode ("encrypt" or "decrypt").
* `encrypt_text()`: Handles retrieving user input, calling `caesar_cipher` in encrypt mode, and displaying the output.
* `decrypt_text()`: Handles retrieving user input, calling `caesar_cipher` in decrypt mode, and displaying the output.
* **GUI Setup:** The section at the bottom initializes the Tkinter window (`root`), sets up labels, entry boxes, and buttons, and defines the visual style (colors and fonts).

---

## 🎨 Design

The GUI uses a dark-themed color scheme for an aesthetic appearance:

* **Background:** `#2E3440` (Dark Blue/Gray)
* **Text/Labels:** `white`
* **Encrypt Button:** `#88C0D0` (Light Blue)
* **Decrypt Button:** `#A3BE8C` (Green/Gray)

---

## 📝 License

This project is open-source and available under the MIT License.
