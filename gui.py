from flask import Flask, render_template, request, redirect, url_for
import tkinter as tk
from tkinter import messagebox
import threading
import requests

app = Flask(__name__)

tasks = []  # List to store tasks

class TodoListGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Todo List")

        self.label_task = tk.Label(self, text="Task:")
        self.label_task.grid(row=0, column=0, padx=5, pady=5)

        self.entry_task = tk.Entry(self, width=50)
        self.entry_task.grid(row=0, column=1, padx=5, pady=5)

        self.button_add = tk.Button(self, text="Add Task", command=self.add_task)
        self.button_add.grid(row=0, column=2, padx=5, pady=5)

        self.listbox_tasks = tk.Listbox(self, width=50)
        self.listbox_tasks.grid(row=1, column=0, columnspan=3, padx=5, pady=5)

        self.button_remove = tk.Button(self, text="Remove Task", command=self.remove_task)
        self.button_remove.grid(row=2, column=0, padx=5, pady=5)

        self.button_complete = tk.Button(self, text="Complete Task", command=self.complete_task)
        self.button_complete.grid(row=2, column=1, padx=5, pady=5)

        self.update_tasks()

    def add_task(self):
        task = self.entry_task.get()
        if task:
            try:
                response = requests.post('http://127.0.0.1:5000/add_task', data={'task': task})
                if response.status_code == 200:
                    self.update_tasks()
                    self.entry_task.delete(0, tk.END)
                else:
                    messagebox.showerror("Error", "Failed to add task.")
            except requests.exceptions.RequestException:
                messagebox.showerror("Error", "Connection to server failed.")
        else:
            messagebox.showwarning("Warning", "Please enter a task.")

    def remove_task(self):
        try:
            index = int(self.listbox_tasks.curselection()[0])
            response = requests.get(f'http://127.0.0.1:5000/remove_task/{index}')
            if response.status_code == 200:
                self.update_tasks()
            else:
                messagebox.showerror("Error", "Failed to remove task.")
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to remove.")
        except requests.exceptions.RequestException:
            messagebox.showerror("Error", "Connection to server failed.")

    def complete_task(self):
        try:
            index = int(self.listbox_tasks.curselection()[0])
            response = requests.get(f'http://127.0.0.1:5000/complete_task/{index}')
            if response.status_code == 200:
                self.update_tasks()
            else:
                messagebox.showerror("Error", "Failed to complete task.")
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to mark as completed.")
        except requests.exceptions.RequestException:
            messagebox.showerror("Error", "Connection to server failed.")

    def update_tasks(self):
        try:
            response = requests.get('http://127.0.0.1:5000/')
            if response.status_code == 200:
                tasks = [task for index, task in response.json()['tasks']]
                self.listbox_tasks.delete(0, tk.END)
                for task in tasks:
                    self.listbox_tasks.insert(tk.END, task)
            else:
                messagebox.showerror("Error", "Failed to retrieve tasks.")
        except requests.exceptions.RequestException:
            messagebox.showerror("Error", "Connection to server failed.")

def start_gui():
    gui = TodoListGUI()
    gui.mainloop()

if __name__ == '__main__':
    threading.Thread(target=start_gui).start()
    app.run(debug=True)