import random
import tkinter as tk

# Generate random number
number = random.randint(1, 100)

# Function to check guess
def check_guess():
    global number
    try:
        guess = int(entry.get())
        
        if guess < number:
            result_label.config(text="Too low!", fg="blue")
        elif guess > number:
            result_label.config(text="Too high!", fg="red")
        else:
            result_label.config(text="🎉 Correct!", fg="green")
    except:
        result_label.config(text="Enter a valid number", fg="orange")

# Create window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("300x200")

# UI Elements
title_label = tk.Label(root, text="Guess Number (1-100)")
title_label.pack(pady=10)

entry = tk.Entry(root)
entry.pack(pady=5)

guess_button = tk.Button(root, text="Check", command=check_guess)
guess_button.pack(pady=5)

result_label = tk.Label(root, text="")
result_label.pack(pady=10)

# Run app
root.mainloop()