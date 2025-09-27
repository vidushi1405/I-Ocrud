import tkinter as tk
from tkinter import simpledialog, messagebox
import json
import os

TASKS_FILE = "tasks.json"  # File to store tasks persistently

# Task class to encapsulate task data
class Task:
    def __init__(self, title, description):
        self.title = title
        self.description = description

# Main application class managing tasks and UI
class TaskApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Persistent Task Manager")
        self.root.geometry("500x400")
        self.tasks = []

        # Create listbox to show tasks
        self.listbox = tk.Listbox(root, font=("Arial", 12), width=60, height=15)
        self.listbox.pack(pady=10)

        # Frame to hold action buttons
        button_frame = tk.Frame(root)
        button_frame.pack(pady=5)

        # CRUD buttons
        tk.Button(button_frame, text="Add Task", width=12, command=self.add_task).grid(row=0, column=0, padx=5)
        tk.Button(button_frame, text="View Task", width=12, command=self.view_task).grid(row=0, column=1, padx=5)
        tk.Button(button_frame, text="Update Task", width=12, command=self.update_task).grid(row=0, column=2, padx=5)
        tk.Button(button_frame, text="Delete Task", width=12, command=self.delete_task).grid(row=0, column=3, padx=5)

        # Load existing tasks from file
        self.load_tasks()
        self.refresh_listbox()

    def load_tasks(self):
        """Load tasks from JSON file on disk"""
        if os.path.exists(TASKS_FILE):
            try:
                with open(TASKS_FILE, "r") as f:
                    data = json.load(f)
                    self.tasks = [Task(item["title"], item["description"]) for item in data]
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load tasks:\n{e}")

    def save_tasks(self):
        """Save current task list to JSON file"""
        try:
            with open(TASKS_FILE, "w") as f:
                data = [{"title": t.title, "description": t.description} for t in self.tasks]
                json.dump(data, f, indent=4)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save tasks:\n{e}")

    def refresh_listbox(self):
        """Refresh the listbox display with current tasks"""
        self.listbox.delete(0, tk.END)
        for idx, task in enumerate(self.tasks, start=1):
            self.listbox.insert(tk.END, f"{idx}. {task.title}")

    def add_task(self):
        """Add a new task by asking user for title and description"""
        title = simpledialog.askstring("Add Task", "Enter task title:", parent=self.root)
        if title:
            description = simpledialog.askstring("Add Task", "Enter task description:", parent=self.root)
            self.tasks.append(Task(title, description))
            self.save_tasks()
            self.refresh_listbox()

    def view_task(self):
        """Display the currently selected task details"""
        selected_idx = self.get_selected_task()
        if selected_idx is not None:
            task = self.tasks[selected_idx]
            messagebox.showinfo("Task Details", f"Title: {task.title}\n\nDescription: {task.description}")

    def update_task(self):
        """Update selected task title and description"""
        selected_idx = self.get_selected_task()
        if selected_idx is not None:
            task = self.tasks[selected_idx]
            new_title = simpledialog.askstring("Update Task", "Update title:", initialvalue=task.title, parent=self.root)
            if new_title:
                new_description = simpledialog.askstring("Update Task", "Update description:", initialvalue=task.description, parent=self.root)
                task.title = new_title
                task.description = new_description
                self.save_tasks()
                self.refresh_listbox()

    def delete_task(self):
        """Delete selected task after confirmation"""
        selected_idx = self.get_selected_task()
        if selected_idx is not None:
            confirm = messagebox.askyesno("Delete Task", "Are you sure you want to delete this task?")
            if confirm:
                self.tasks.pop(selected_idx)
                self.save_tasks()
                self.refresh_listbox()

    def get_selected_task(self):
        """Get index of selected task in listbox (None if nothing selected)"""
        try:
            return self.listbox.curselection()[0]
        except IndexError:
            messagebox.showwarning("Error", "Please select a task first")
            return None

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskApp(root)
    root.mainloop()
