import tkinter as tk
from tkinter import messagebox


def show_info():
    messagebox.showinfo("Info", "Pink is nice")

def show_warning():
    messagebox.showwarning("Warning", "Bad Weather")

def yes_no_cancel():
    response = messagebox.askyesnocancel("Yes No Cancel", "Do you want to save this file?")
    if response is True:
        messagebox.showinfo("True", "File data saved")
    
    elif response is False:
        messagebox.showwarning("False", "File data not saved")
    
    else:
        messagebox.showerror("Cancel", "ugdyuiwocv")


window = tk.Tk()
window.geometry("500x500")
window.config(bg = "white")
window.title("Message Boxes")


info_button = tk.Button(window, text = "Show Info", command = show_info)
info_button.pack(pady= 5)

warning_button = tk.Button(window, text = "WARNING!", command= show_warning)
warning_button.pack(pady= 5)

yes_no_cancel_button = tk.Button(window, text = "Yes, No and Cancel Message", command= yes_no_cancel)
yes_no_cancel_button.pack(pady= 5)

retry_cancel_button = tk.Button(window, text = "Retry and Cancel Message")
retry_cancel_button.pack(pady= 5)












window.mainloop()