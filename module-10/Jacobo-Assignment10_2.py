# Name: Walter Jacobo
# Date: December 2026
# Assignment: CSD325 Module 10.2 - GUI ToDo
# Purpose: Modify a scrolling Tkinter To-Do app with custom colors,
#          right-click deletion, instructions, and a File > Exit menu.
# Based on Chapter 2, Listing 2.2 (Chapter2-2.py), Tkinter By Example,
# by David Love: https://github.com/Dvlv/Tkinter-By-Example

import tkinter as tk
from tkinter import messagebox


class Todo(tk.Tk):
    """Create a scrolling To-Do list with add and delete controls."""

    def __init__(self):
        super().__init__()
        self.title("Jacobo-ToDo")
        self.geometry("350x440")
        self.tasks = []

        # Two complementary task colors: blue and orange.
        self.colour_schemes = [
            {"bg": "#245A81", "fg": "white"},
            {"bg": "#F2AA4C", "fg": "#1B2631"},
        ]

        # File menu provides an ordinary way to close the app.
        menu_bar = tk.Menu(self)
        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="Exit", command=self.destroy)
        menu_bar.add_cascade(label="File", menu=file_menu)
        self.config(menu=menu_bar)

        # Keep the tutorial's scrolling canvas and task frame structure.
        self.list_frame = tk.Frame(self)
        self.list_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        self.tasks_canvas = tk.Canvas(
            self.list_frame, bg="#F3F5F7", highlightthickness=0
        )
        self.tasks_frame = tk.Frame(self.tasks_canvas, bg="#F3F5F7")
        self.text_frame = tk.Frame(self)
        self.scrollbar = tk.Scrollbar(
            self.list_frame, orient="vertical", command=self.tasks_canvas.yview
        )
        self.tasks_canvas.configure(yscrollcommand=self.scrollbar.set)

        self.tasks_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas_frame = self.tasks_canvas.create_window(
            (0, 0), window=self.tasks_frame, anchor="nw"
        )

        # Show instructions clearly above the entry field.
        self.instructions = tk.Label(
            self.text_frame,
            text="Type a task and press Enter. Right-click a task to delete it.",
            bg="#245A81",
            fg="white",
            padx=8,
            pady=9,
            wraplength=325,
        )
        self.instructions.pack(side=tk.TOP, fill=tk.X)

        self.task_create = tk.Text(
            self.text_frame, height=3, bg="white", fg="black", wrap="word"
        )
        self.task_create.pack(side=tk.TOP, fill=tk.X)
        self.text_frame.pack(side=tk.BOTTOM, fill=tk.X)
        self.task_create.focus_set()

        # Press Enter to add a task without inserting a new line.
        self.task_create.bind("<Return>", self.add_task)
        self.tasks_frame.bind("<Configure>", self.on_frame_configure)
        self.tasks_canvas.bind("<Configure>", self.task_width)
        self.tasks_canvas.bind_all("<MouseWheel>", self.mouse_scroll)
        self.tasks_canvas.bind_all("<Button-4>", self.mouse_scroll)
        self.tasks_canvas.bind_all("<Button-5>", self.mouse_scroll)

    def add_task(self, event=None):
        """Add a labeled task when the user presses Enter."""
        task_text = self.task_create.get("1.0", tk.END).strip()
        if task_text:
            new_task = tk.Label(
                self.tasks_frame, text=task_text, pady=10, padx=8,
                anchor="w", wraplength=300,
            )
            self.set_task_colour(len(self.tasks), new_task)
            new_task.bind("<Button-3>", self.remove_task)
            new_task.pack(side=tk.TOP, fill=tk.X)
            self.tasks.append(new_task)
            self.task_create.delete("1.0", tk.END)
            self.on_frame_configure()
        return "break"

    def remove_task(self, event):
        """Ask for confirmation before deleting a right-clicked task."""
        task = event.widget
        if messagebox.askyesno("Delete Task", f"Delete '{task.cget('text')}'?"):
            self.tasks.remove(task)
            task.destroy()
            self.recolour_tasks()
            self.on_frame_configure()

    def recolour_tasks(self):
        """Keep alternating colors after a task is deleted."""
        for index, task in enumerate(self.tasks):
            self.set_task_colour(index, task)

    def set_task_colour(self, position, task):
        """Apply alternating blue and orange styles."""
        scheme = self.colour_schemes[position % 2]
        task.configure(bg=scheme["bg"], fg=scheme["fg"])

    def on_frame_configure(self, event=None):
        """Update the scroll region as tasks are added or deleted."""
        self.tasks_canvas.configure(scrollregion=self.tasks_canvas.bbox("all"))

    def task_width(self, event):
        """Fit the task list to the available canvas width."""
        self.tasks_canvas.itemconfigure(self.canvas_frame, width=event.width)

    def mouse_scroll(self, event):
        """Scroll the task list with the mouse wheel."""
        if getattr(event, "delta", 0):
            movement = -1 if event.delta > 0 else 1
        else:
            movement = 1 if event.num == 5 else -1
        self.tasks_canvas.yview_scroll(movement, "units")


if __name__ == "__main__":
    app = Todo()
    app.mainloop()
