"""
    Name: autofolder.py
    Author: Paul Gray
    Created: 09/14/2025
    Purpose: To better sort files.
"""

"""
AutoFolder - A Smart File Organizer

Problem Statement:
My Downloads folder is always cluttered with files of all kinds — images, PDFs, installers, etc. 
It's annoying to clean it up manually all the time. This project, called "AutoFolder," is a Python 
program that organizes files into folders by type or by date. It will make my computer feel less 
messy, and it's a great way for me to practice using file operations and GUIs in Python.

AI Usage:
I used ChatGPT to help brainstorm the project idea, explain how to move files in Python, 
and help with building the tkinter GUI. I modified all generated code and learned from each change.
"""

import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

def organize_by_type(folder_path):
    try:
        for file in os.listdir(folder_path):
            full_path = os.path.join(folder_path, file)
            if os.path.isfile(full_path):
                ext = file.split('.')[-1]
                ext_folder = os.path.join(folder_path, ext.upper() + "_Files")
                os.makedirs(ext_folder, exist_ok=True)
                shutil.move(full_path, os.path.join(ext_folder, file))
        messagebox.showinfo("Success", "Files organized by type.")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def browse_folder():
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        organize_by_type(folder_selected)

# GUI Setup
window = tk.Tk()
window.title("AutoFolder - File Organizer")
window.geometry("400x200")

label = tk.Label(window, text="Click to select a folder to organize:")
label.pack(pady=20)

browse_button = tk.Button(window, text="Browse Folder", command=browse_folder)
browse_button.pack(pady=10)

window.mainloop()