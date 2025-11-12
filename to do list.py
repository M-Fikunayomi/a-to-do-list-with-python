import tkinter as tk
from tkinter import messagebox
import json
import os

# File to store tasks
FILE_NAME = "tasks.json"

# Load saved tasks if file exists
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save tasks to JSON file
def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

# Add a new task
def add_task():
    task = entry.get().strip()
    if task:
        tasks.append({"title": task, "done": False})
        listbox.insert(tk.END, f"❌ {task}")
        entry.delete(0, tk.END)
        save_tasks()
    else:
        messagebox.showwarning("Warning", "Task cannot be empty!")

# Delete selected task
def delete_task():
    try:
        index = listbox.curselection()[0]
        del tasks[index]
        listbox.delete(index)
        save_tasks()
    except IndexError:
        messagebox.showwarning("Warning", "No task selected!")

# Mark selected task as done
def mark_done():
    try:
        index = listbox.curselection()[0]
        tasks[index]["done"] = True
        task = tasks[index]["title"]
        listbox.delete(index)
        listbox.insert(index, f"✅ {task}")
        save_tasks()
        check_achievements()
    except IndexError:
        messagebox.showwarning("Warning", "No task selected!")

# Mark selected task as not done
def mark_not_done():
    try:
        index = listbox.curselection()[0]
        tasks[index]["done"] = False
        task = tasks[index]["title"]
        listbox.delete(index)
        listbox.insert(index, f"❌ {task}")
        save_tasks()
    except IndexError:
        messagebox.showwarning("Warning", "No task selected!")

# Check if achievements are unlocked
def check_achievements():
    completed = sum(1 for t in tasks if t["done"])
    if completed == 5:
        messagebox.showinfo("🏆 Achievement Unlocked!", "You’ve completed 5 tasks! Great job!")
    elif completed == 10:
        messagebox.showinfo("🏅 Achievement Unlocked!", "10 tasks done! You’re unstoppable!")

# GUI setup
window = tk.Tk()
window.title("My To-Do List 📝")
window.geometry("350x500")
window.config(bg="#f0f0f0")

# Title Label
tk.Label(window, text="My To-Do List", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=10)

# Entry Box
entry = tk.Entry(window, width=30, font=("Arial", 12))
entry.pack(pady=5)

# Add Button
add_button = tk.Button(window, text="Add Task", command=add_task, bg="#4CAF50", fg="white", width=12)
add_button.pack(pady=5)

# Radio Buttons for task status
status_var = tk.StringVar(value="not_done")
tk.Radiobutton(window, text="Mark as Done", variable=status_var, value="done", bg="#f0f0f0").pack()
tk.Radiobutton(window, text="Mark as Not Done", variable=status_var, value="not_done", bg="#f0f0f0").pack()

# Apply status button
def apply_status():
    if status_var.get() == "done":
        mark_done()
    else:
        mark_not_done()

tk.Button(window, text="Apply Status", command=apply_status, bg="#2196F3", fg="white", width=12).pack(pady=5)

# Delete Button
delete_button = tk.Button(window, text="Delete Task", command=delete_task, bg="#f44336", fg="white", width=12)
delete_button.pack(pady=5)

# Listbox for tasks
listbox = tk.Listbox(window, width=40, height=15, font=("Arial", 11))
listbox.pack(pady=10)

# Load existing tasks
tasks = load_tasks()
for t in tasks:
    prefix = "✅" if t["done"] else "❌"
    listbox.insert(tk.END, f"{prefix} {t['title']}")

window.mainloop()
