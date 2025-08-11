import tkinter as tk
from tkinter import messagebox

def add_task():
    task = task_entry.get()
    if task != "":
        tasks_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task.")

def delete_task():
    try:
        selected_task_index = tasks_listbox.curselection()[0]
        tasks_listbox.delete(selected_task_index)
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to delete.")

def mark_done():
    try:
        selected_task_index = tasks_listbox.curselection()[0]
        task = tasks_listbox.get(selected_task_index)
        tasks_listbox.delete(selected_task_index)
        tasks_listbox.insert(tk.END, f"✔ {task}")
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to mark as done.")

# Main window
root = tk.Tk()
root.title("To-Do List")
root.geometry("300x400")

# Entry box
task_entry = tk.Entry(root, width=25, font=("Arial", 14))
task_entry.pack(pady=10)

# Buttons
add_button = tk.Button(root, text="Add Task", command=add_task)
add_button.pack(pady=5)

delete_button = tk.Button(root, text="Delete Task", command=delete_task)
delete_button.pack(pady=5)

done_button = tk.Button(root, text="Mark as Done", command=mark_done)
done_button.pack(pady=5)

# Task list
tasks_listbox = tk.Listbox(root, width=30, height=10, selectmode=tk.SINGLE, font=("Arial", 12))
tasks_listbox.pack(pady=10)

# Run app
root.mainloop()
