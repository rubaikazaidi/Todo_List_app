# my tasks.
### A Minimalist Desktop To-Do List App

A lightweight desktop To-Do List application built using Python and Tkinter. Designed with a minimalist, macOS-inspired dark interface, the app provides a simple and convenient way to organise everyday tasks.

---
## ✦ Why I Created This

During Grade 11, I wanted a simple to-do list that I could keep open on my screen throughout the day, so I wouldn't have to switch between applications or go through multiple steps just to add or remove a task.

I also wanted it to feel like a natural part of my workspace. Since I spend a lot of time using my laptop and other tech, I wanted an interface that complemented their aesthetics rather than looking tacky or out of place.

The idea was to create something that was always accessible, easy to use and visually minimal. No unnecessary features, no complicated menus, just a small application that does exactly what I need it to.

## ✦ Preview

<p align="center">
  <img src="app-preview.jpeg" width="250">
</p>

*The app running on macOS Dark Mode*

---

## ✦ Features

- **Add Tasks:** Quickly add tasks using the input field or press Enter.
- **Delete Tasks:** Select and remove individual tasks.
- **Clear All:** Remove all tasks at once.
- **Persistent Storage:** Tasks are saved locally in a JSON file and automatically loaded when the app is reopened.
- **Minimalist Interface:** A compact, dark-themed interface with custom rounded buttons, designed to complement the aesthetics of a Mac desktop.


## ✦ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Tkinter | GUI development |
| ttkbootstrap | Window styling |
| JSON | Local task storage |

## ✦ Project Structure

```text
my-tasks/
│
├── app.py
├── tasks.json
├── app-preview.jpeg
└── README.md
```

## ✦ Getting Started

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd my-tasks
```

### 3. Install dependencies

```bash
pip install ttkbootstrap
```

### 4. Run the application

```bash
python3 app.py
```

## ✦ What I Learned

Through this project, I explored:

- Building graphical user interfaces using Tkinter.
- Organising application logic using Python functions.
- Handling user interactions through event binding.
- Saving and retrieving information using JSON.
- Customising GUI elements and drawing rounded buttons using Tkinter Canvas.
- Managing local files using Python's `os` module.

---

*A little less clutter, a little more organisation.*

**Built with Python.**
