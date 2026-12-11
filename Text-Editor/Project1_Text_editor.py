# Creating a text editor project.

import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path

#Main window code

root= tk.Tk()
root.title("Text Editor")
root.geometry("800x600")
#root.configure(background="black")

#Create a text area

text_area= tk.Text(
    root,
    wrap=tk.WORD,
    font=("Helvetica", 18),
    background="white",
    foreground="black"
)

text_area.pack(expand=True, fill=tk.BOTH)

#Function to create a new file

def new_file():
    text_area.delete(1.0, tk.END)
    root.title("Untitled - Text Editor")

#function to open a new file

def open_file():
    file_path= filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=(("Text Files", "*.txt"), ("All Files", "*.*"))
    )

    if file_path:
        with open(file_path, "r", encoding="utf-8") as File:
            text_area.delete(1.0, tk.END)
            text_area.insert(tk.END, File.read())
        root.title(f"{Path(file_path).name} - Text Editor")

#Function to save the file

def save_file():
    file_path= filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=(("Text Files", "*.txt"), ("All Files", "*.*"))
    )

    if file_path:
        with open(file_path, "w", encoding="utf-8") as file1:
            file1.write(text_area.get(1.0, tk.END))
        root.title(f"{Path(file_path).name} - Text Editor")
        messagebox.showinfo("Save File", "File saved successfully")

#Create a menu bar

menu_bar=tk.Menu(root)
root.config(menu=menu_bar)
file_menu=tk.Menu(menu_bar)

#add file menu to menu bar:

menu_bar.add_cascade(label="File", menu=file_menu)

file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)


# menu_bar.add_cascade(label="Edit", menu=file_menu)
# menu_bar.add_cascade(label="View", menu=file_menu)
# menu_bar.add_cascade(label="Help", menu=file_menu)

#It starts and keeps the window open:

root.mainloop()
