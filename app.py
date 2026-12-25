import ttkbootstrap as tb
from ttkbootstrap.constants import *
import json
import os

# ---------- Setup ----------
app = tb.Window(themename="cosmo")
app.title("To-Do List")
app.geometry("400x500")

TASK_FILE = "tasks.json"

# ---------- Functions ----------
def load_tasks():
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, "r") as file:
            return json.load(file)
    return []

def save_tasks():
    with open(TASK_FILE, "w") as file:
        json.dump(tasks, file)

def add_task():
    task = entry.get()
    if task.strip():
        tasks.append(task)
        listbox.insert(END, task)
        entry.delete(0, END)
        save_tasks()

def delete_task():
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        listbox.delete(index)
        tasks.pop(index)
        save_tasks()

def clear_all():
    listbox.delete(0, END)
    tasks.clear()
    save_tasks()

# ---------- UI ----------
frame = tb.Frame(app, padding=20, bootstyle="light")
frame.pack(fill=BOTH, expand=True, padx=20, pady=20)

title = tb.Label(frame, text="📝 To-Do List", font=("Arial", 20, "bold"))
title.pack(pady=10)

entry = tb.Entry(frame, width=30)
entry.pack(pady=10)

btn_frame = tb.Frame(frame)
btn_frame.pack(pady=10)

add_btn = tb.Button(btn_frame, text="Add", bootstyle="success", command=add_task)
add_btn.pack(side=LEFT, padx=5)

del_btn = tb.Button(btn_frame, text="Delete", bootstyle="danger", command=delete_task)
del_btn.pack(side=LEFT, padx=5)

clear_btn = tb.Button(frame, text="Clear All", bootstyle="warning", command=clear_all)
clear_btn.pack(pady=5)

listbox = tb.Listbox(frame, width=40, height=12)
listbox.pack(pady=10)

# ---------- Load Existing Tasks ----------
tasks = load_tasks()
for task in tasks:
    listbox.insert(END, task)

# ---------- Run App ----------
app.mainloop()
