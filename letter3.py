import tkinter as tk
from collections import Counter
import string

def count_characters():
    sentence = text_input.get("1.0", tk.END)
    letters = [char.lower() for char in sentence if char.isalpha()]
    digits = [char for char in sentence if char.isdigit()]
    punctuation = [char for char in sentence if char in string.punctuation]

    letter_counts = Counter(letters)
    digit_counts = Counter(digits)
    punct_counts = Counter(punctuation)

    result_output.delete("1.0", tk.END)

    result_output.insert(tk.END, "--- Letter Frequencies ---\n")
    for char in sorted(letter_counts):
        result_output.insert(tk.END, f"{char}: {letter_counts[char]}\n")

    result_output.insert(tk.END, "\n--- Number Frequencies ---\n")
    for char in sorted(digit_counts):
        result_output.insert(tk.END, f"{char}: {digit_counts[char]}\n")

    result_output.insert(tk.END, "\n--- Punctuation Frequencies ---\n")
    for char in sorted(punct_counts):
        result_output.insert(tk.END, f"{char}: {punct_counts[char]}\n")

def clear_text():
    text_input.delete("1.0", tk.END)
    result_output.delete("1.0", tk.END)

# Setup GUI
root = tk.Tk()
root.title("Letter, Number, and Punctuation Frequency Counter")
root.geometry("1000x1000")
root.resizable(False, False)

# Input section
tk.Label(root, text="Enter a sentence:").pack(pady=5)
text_input = tk.Text(root, height=4, width=60)
text_input.pack()

# Buttons
tk.Button(root, text="Count Characters", command=count_characters).pack(pady=10)
tk.Button(root, text="Clear", command=clear_text).pack()

# Output section
tk.Label(root, text="Frequencies:").pack(pady=5)
result_output = tk.Text(root, height=20, width=60)
result_output.pack()

# Run the app
root.mainloop()