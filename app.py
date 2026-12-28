
import ttkbootstrap as tb
from ttkbootstrap.constants import *
import tkinter as tk
import json
import os

# ---------- Colours ----------
BG = "#121212"
PANEL = "#1C1C1E"
BUTTON = "#303034"        # Dark grey buttons
BUTTON_HOVER = "#3B3B40"  # Slightly lighter on hover
TEXT = "#FFFFFF"          # White button textp
MUTED = "#88888D"
BORDER = "#333336"
PLACEHOLDER = "#88888D"

# ---------- Setup ----------
app = tb.Window(themename="darkly")
app.title("To-Do")
app.geometry("310x430")
app.resizable(False, False)
app.configure(bg=BG)

TASK_FILE = "tasks.json"
PLACEHOLDER_TEXT = "Enter a task..."

# ---------- Functions ----------
def load_tasks():
    if os.path.exists(TASK_FILE):
        try:
            with open(TASK_FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []

def save_tasks():
    with open(TASK_FILE, "w") as file:
        json.dump(tasks, file)

def add_task(event=None):
    task = entry.get().strip()

    if task and task != PLACEHOLDER_TEXT:
        tasks.append(task)
        listbox.insert(END, "   " + task)
        save_tasks()
        entry.delete(0, END)

    return "break"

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

# ---------- Placeholder Functions ----------
def show_placeholder(event=None):
    if not entry.get():
        entry.insert(0, PLACEHOLDER_TEXT)
        entry.config(fg=PLACEHOLDER)

def hide_placeholder(event=None):
    if entry.get() == PLACEHOLDER_TEXT:
        entry.delete(0, END)
        entry.config(fg=TEXT)

# ---------- Main Container ----------
main = tk.Frame(app, bg=BG)
main.pack(fill=BOTH, expand=True, padx=17, pady=16)

# ---------- Heading ----------
heading = tk.Label(
    main,
    text="my tasks.",
    font=("Helvetica", 21, "bold"),
    fg=TEXT,
    bg=BG
)
heading.pack(anchor="w")

subtitle = tk.Label(
    main,
    text="A little progress every day.",
    font=("Helvetica", 9),
    fg=MUTED,
    bg=BG
)
subtitle.pack(anchor="w", pady=(2, 12))

# ---------- Task List ----------
list_frame = tk.Frame(main, bg=BG)
list_frame.pack(fill=BOTH, expand=True)

listbox = tk.Listbox(
    list_frame,
    font=("Helvetica", 11),
    bg=BG,
    fg=TEXT,
    selectbackground=BUTTON_HOVER,
    selectforeground=TEXT,
    borderwidth=0,
    highlightthickness=0,
    activestyle="none",
    relief="flat"
)
listbox.pack(fill=BOTH, expand=True)

# ---------- Bottom Controls ----------
bottom = tk.Frame(main, bg=BG)
bottom.pack(fill=X, side=BOTTOM, pady=(12, 0))

# ---------- Task Entry ----------
entry = tk.Entry(
    bottom,
    font=("Helvetica", 11),
    bg=PANEL,
    fg=TEXT,
    insertbackground=TEXT,
    relief="flat",
    borderwidth=0,
    highlightthickness=1,
    highlightbackground=BORDER,
    highlightcolor="#66666A"
)
entry.pack(fill=X, ipady=10, pady=(0, 10), padx=1)

entry.bind("<FocusIn>", hide_placeholder)
entry.bind("<FocusOut>", show_placeholder)
entry.bind("<Return>", add_task)

show_placeholder()


# ---------- Custom Dark Grey Buttons ----------

def create_button(parent, text, command):
    width = 85
    height = 34
    radius = 9

    canvas = tk.Canvas(
        parent,
        width=width,
        height=height,
        bg=BG,
        highlightthickness=0,
        bd=0,
        cursor="arrow"
    )

    def draw_button(color):
        canvas.delete("all")

        # Rounded rectangle
        canvas.create_arc(
            0, 0, radius*2, radius*2,
            start=90, extent=90,
            fill=color, outline=color
        )
        canvas.create_arc(
            width-radius*2, 0, width, radius*2,
            start=0, extent=90,
            fill=color, outline=color
        )
        canvas.create_arc(
            0, height-radius*2, radius*2, height,
            start=180, extent=90,
            fill=color, outline=color
        )
        canvas.create_arc(
            width-radius*2, height-radius*2, width, height,
            start=270, extent=90,
            fill=color, outline=color
        )

        canvas.create_rectangle(
            radius, 0, width-radius, height,
            fill=color, outline=color
        )
        canvas.create_rectangle(
            0, radius, width, height-radius,
            fill=color, outline=color
        )

        canvas.create_text(
            width/2,
            height/2,
            text=text,
            fill="#FFFFFF",
            font=("Helvetica", 9)
        )

    draw_button("#303034")

    canvas.bind("<Button-1>", lambda event: command())
    canvas.bind("<Enter>", lambda event: draw_button("#303034"))
    canvas.bind("<Leave>", lambda event: draw_button("#303034"))

    return canvas


buttons = tk.Frame(bottom, bg=BG)
buttons.pack(fill=X)

add_btn = create_button(buttons, "+ Add", add_task)
add_btn.pack(side=LEFT, expand=True)

del_btn = create_button(buttons, "Delete", delete_task)
del_btn.pack(side=LEFT, expand=True)

clear_btn = create_button(buttons, "Clear", clear_all)
clear_btn.pack(side=LEFT, expand=True)


# ---------- Load Existing Tasks ----------
tasks = load_tasks()

for task in tasks:
    listbox.insert(END, "   " + task)

# ---------- Run ----------
app.mainloop()
