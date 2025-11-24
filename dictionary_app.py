import tkinter as tk
from tkinter import messagebox
import json

# Load dictionary data
with open("words.json", "r") as f:
    dictionary_data = json.load(f)

def search_word():
    word = entry.get().lower()

    if word == "":
        messagebox.showwarning("Input Error", "Please enter a word")
        return

    if word in dictionary_data:
        meaning = dictionary_data[word]["meaning"]
        synonyms = ", ".join(dictionary_data[word]["synonyms"])
        antonyms = ", ".join(dictionary_data[word]["antonyms"])

        result_label.config(text=f"""
Meaning: {meaning}

Synonyms: {synonyms if synonyms else 'None'}

Antonyms: {antonyms if antonyms else 'None'}
""")
    else:
        result_label.config(text="Word not found in dictionary.")

# GUI setup
root = tk.Tk()
root.title("Offline Dictionary App")
root.geometry("450x350")
root.config(bg="#E8F0FE")

title_label = tk.Label(root, text="Offline Dictionary", font=("Arial", 20, "bold"), bg="#E8F0FE")
title_label.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 14), justify="center")
entry.pack(pady=10)

search_btn = tk.Button(root, text="Search", font=("Arial", 14), command=search_word)
search_btn.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 14), bg="#E8F0FE", justify="left")
result_label.pack(pady=10)

root.mainloop()
