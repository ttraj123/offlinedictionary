# Offline Dictionary App (Python + Tkinter)

This project is a simple **Offline Dictionary Application** built using **Python**, **Tkinter**, and a **JSON database**.  
It allows users to search for:

- Word meaning  
- Synonyms  
- Antonyms  

All data is stored locally inside `words.json`, so **no internet connection** is required.

---

## 📂 Project Structure

dictionary-app/
│
├── dictionary_app.py # Main application file
├── words.json # Local dictionary database
└── README.md # Project documentation


---

## 🛠️ Technologies Used

- **Python 3**
- **Tkinter** (for GUI)
- **JSON** (for offline data storage)

---

## ▶️ How to Run the Project

### **Step 1: Install Python**
Make sure Python 3 is installed on your system.  
Check with:


---

### **Step 2: Place the files correctly**
Your folder should look like:

dictionary_app.py
words.json
README.md


Both `dictionary_app.py` and `words.json` must be in the **same folder**.

---

### **Step 3: Run the Application**

Open terminal / cmd inside the folder and run:

python dictionary_app.py


This will launch the Tkinter window.

---

## 📝 How It Works

1. The user types a word into the input box.  
2. The app searches the word inside `words.json`.  
3. If found, it displays:
   - Meaning  
   - Synonyms  
   - Antonyms  
4. If not found, an error message is shown.

---

## 📚 Sample Words in `words.json`

- apple  
- happy  
- fast  
- bright  

You can add more words to the JSON file to expand your dictionary.

---


