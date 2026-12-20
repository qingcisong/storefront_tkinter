import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import pickle
import os

root = tk.Tk()
root.geometry("200x200")
root.resizable(False, False)
root.title("storefront project")
root.title("Main Window")
def get_back():
    root.deiconify()
def show_choice():
    return 4
def hide_window(new_window):
    new_window.withdraw()

def window_owner():
    new_window = tk.Toplevel(root)
    new_window.geometry("700x700")
    new_window.title("Owner Window")
    tk.Label(new_window, text="hello owner")
    root.withdraw()

# Labels and entries
    Label(root, text="Enter product name: ").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    Label(root, text="Enter product expanse: ").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    Label(root, text="Enter sell price: ").grid(row=2, column=0, sticky="w", padx=5, pady=5)
    Label(root, text="Enter quantity: ").grid(row=3, column=0, sticky="w", padx=5, pady=5)

    Button(new_window, text="Okay", command=show_choice).grid(row=3, column=0, padx=5,pady=10)
    Button(new_window, text="Back", command=lambda: [get_back(),hide_window(new_window)]).grid(row=1, column=2, padx=5, pady=10)
    Button(new_window, text="Quit", command=root.destroy).grid(row=4, column=4, padx=5,pady=10)

def window_customer():
    new_window = tk.Toplevel(root)
    new_window.geometry("700x700")
    new_window.title("Customer Window")
    tk.Label(new_window, text="hello customer")
    root.withdraw()
    Button(new_window, text="Okay", command=show_choice).grid(row=1, column=0, padx=5,pady=10)
    Button(new_window, text="Back", command=lambda:[get_back(),hide_window(new_window)]).grid(row=1, column=2, padx=5, pady=10)
    Button(new_window, text="Quit", command=root.destroy).grid(row=1, column=4, padx=5,pady=10)

Label(root, text="You use this program for: ").grid(row=0, column=0, sticky="w",padx=1, pady=1)
tk.Button(root, text="for view store", command=window_owner).grid(row=1, column=0,padx=5, pady=10)
tk.Button(root, text="for show customer", command=window_customer).grid(row=2,column=0, padx=5, pady=10)
root.mainloop()
