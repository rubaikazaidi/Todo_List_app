# 📝 To-Do List Application

A simple desktop-based To-Do List application built using Python and `ttkbootstrap`. The application allows users to add, delete, and manage daily tasks through a clean graphical user interface, with tasks automatically saved locally for future sessions.

## ✨ Features

- **Add Tasks:** Enter and add new tasks to your to-do list.
- **Delete Tasks:** Select and remove individual tasks.
- **Clear All:** Remove all tasks from the list at once.
- **Persistent Storage:** Tasks are saved in a local JSON file and automatically loaded when the application is reopened.
- **User-Friendly Interface:** A clean and minimal GUI built with `ttkbootstrap`.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **Tkinter** – GUI framework.
- **ttkbootstrap** – Modern styling and themed widgets.
- **JSON** – Local data storage.

## 📋 Requirements

- Python 3.x
- ttkbootstrap

## ⚙️ Installation & Setup

1. Clone this repository:

   ```bash
   git clone https://github.com/your-username/your-repository.git
   ```

2. Navigate to the project directory:

   ```bash
   cd your-repository
   ```

3. Install the required dependency:

   ```bash
   pip install ttkbootstrap
   ```

4. Run the application:

   ```bash
   python todo.py
   ```

## 📁 Project Structure

```text
To-Do-List/
│
├── todo.py       # Main application
├── tasks.json    # Automatically generated task storage
└── README.md     # Project documentation
```

*Note: `tasks.json` is automatically created when tasks are saved for the first time.*

## 💾 Data Storage

The application uses Python's built-in `json` module to store tasks locally. This allows previously added tasks to remain available even after the application is closed and reopened.

## 🚀 Future Improvements

- Add task completion checkboxes.
- Introduce task categories and priorities.
- Add deadlines and reminders.
- Improve the interface with additional themes and customization options.

## 📄 License

This project is open-source and available for personal and educational use.
