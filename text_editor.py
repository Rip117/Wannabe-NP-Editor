import os
import subprocess
import sys
import tkinter as tk
from tkinter import messagebox
from tkinter import font as tkfont
from tkinter.filedialog import askopenfilename, asksaveasfilename

APP_NAME = "Wannabe NP Editor"
FILE_TYPES = [("Text Files", "*.txt"), ("All Files", "*.*")]

#Open a file for editing
def open_file(window, text_edit):
    filepath = askopenfilename(
        defaultextension="txt",
        filetypes=FILE_TYPES
    )
    if not filepath:
        return

    text_edit.delete(1.0, tk.END)
    with open(filepath,"r") as f:
        content = f.read()
        text_edit.insert(tk.END, content)
    window.title(f"Open File: - {filepath}")

#save the current file
def save_file(window, text_edit):
    filepath = asksaveasfilename(
        defaultextension="txt",
        filetypes=FILE_TYPES,
    )
    if not filepath:
        return

    with open(filepath, "w") as f:
        content = text_edit.get(1.0, tk.END)
        f.write(content)
    window.title(f"Saved File: - {filepath}")

#Create a new file
def new_file(window, text_edit):
    text_edit.delete(1.0, tk.END)
    window.title("New File")

def new_window():
    main()

#Save the current file with a new name
def save_as_file(window, text_edit):
    filepath = asksaveasfilename(
        defaultextension="txt",
        filetypes=FILE_TYPES,
    )
    if not filepath:
        return

    with open(filepath, "w") as f:
        content = text_edit.get(1.0, tk.END)
        f.write(content)
    window.title(f"Saved As File: - {filepath}")

#Undo and Redo actions
def undo_action(text_edit):
    text_edit.edit_undo()

def redo_action(text_edit):
    text_edit.edit_redo()

#Show the about window
def show_about():
    about_window = tk.Toplevel()
    about_window.title("About")
    about_window.geometry("300x150")
    about_label = tk.Label(about_window, text="Simple Text Editor\nVersion 0.1\nCreated by Sayanta", justify="center")
    about_label.pack(expand=True)

#Status bar update function
def update_status_bar(status_bar, text_edit):
    content = text_edit.get(1.0, tk.END)
    lines = content.count("\n")
    words = len(content.split())
    status_bar.config(text=f"Ln: {lines}, Col: {len(content.splitlines()[-1])} | Words: {words} | Characters: {len(content)}")

#main function to create the GUI
def main():
    window = tk.Tk()
    window.title("Untitled - Wannabe NP Editor")
    window.rowconfigure(0, minsize=400, weight=1)
    window.columnconfigure(1, minsize=500, weight=1)

    text_edit = tk.Text(window, font="Sintony 18", undo=True)
    text_edit.grid(row=0, column=1, sticky="nsew")

    scrollbar = tk.Scrollbar(window, command=text_edit.yview)
    scrollbar.grid(row=0, column=2, sticky="ns")
    text_edit.config(yscrollcommand=scrollbar.set)

    menubar = tk.Menu(window, font="Sintony 12", bg="#3ce5f1", fg="#8A1111")
    window.config(menu=menubar)

    #File menu
    file_menu = tk.Menu(menubar, tearoff=0, font="Sintony 12")
    menubar.add_cascade(label="File", menu=file_menu, font="Sintony 12")
    file_menu.add_command(label="New", command=lambda: new_file(window, text_edit))
    file_menu.add_command(label="New Window", command=lambda: new_window())
    file_menu.add_command(label="Open", command=lambda: open_file(window, text_edit))
    file_menu.add_command(label="Save", command=lambda: save_file(window, text_edit))
    file_menu.add_command(label="Save As", command=lambda: save_as_file(window, text_edit))

    #Edit menu
    edit_menu = tk.Menu(menubar, tearoff=0, font="Sintony 12")
    menubar.add_cascade(label="Edit", menu=edit_menu, font="Sintony 12")
    edit_menu.add_command(label="Undo", command=lambda: undo_action(text_edit))
    edit_menu.add_command(label="Redo", command=lambda: redo_action(text_edit))
    
    #Help menu
    help_menu = tk.Menu(menubar, tearoff=0, font="Sintony 12")
    menubar.add_cascade(label="Help", menu=help_menu, font="Sintony 12")
    help_menu.add_command(label="About", command=lambda: show_about())

    #Status bar
    status_bar = tk.Label(window, text="Ln: 1, Col: 1 | Words: 0 | Characters: 0", anchor="w", font="Sintony 12")
    status_bar.grid(row=1, column=0, columnspan=3, sticky="ew")
    text_edit.bind("<KeyRelease>", lambda event: update_status_bar(status_bar, text_edit))
    text_edit.bind("<ButtonRelease>", lambda event: update_status_bar(status_bar, text_edit))

    #Frame for the text editor
    frame = tk.Frame(window, relief=tk.RAISED, bd=2)
    frame.grid(row=0, column=0, sticky="ns")

    #Buttons for the frame
    window.bind("<Control-s>", lambda event: save_file(window, text_edit))
    window.bind("<Control-o>", lambda event: open_file(window, text_edit))
    window.bind("<Control-n>", lambda event: new_file(window, text_edit))
    window.bind("<Control-Shift-s>", lambda event: save_as_file(window, text_edit))
    window.bind("<Control-z>", lambda event: undo_action(text_edit))
    window.bind("<Control-y>", lambda event: redo_action(text_edit))

    window.mainloop()  


if __name__ == "__main__":  
    main()

