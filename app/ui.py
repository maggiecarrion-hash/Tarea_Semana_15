import tkinter as tk
from .logic import TaskManager

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Mi Lista de Tareas")
        self.manager = TaskManager()

        # Entrada de texto
        self.entry = tk.Entry(root, width=30)
        self.entry.pack(pady=10)
        self.entry.bind("<Return>", lambda e: self.add_task()) # Evento ENTER

        # Lista visual
        self.listbox = tk.Listbox(root, width=40)
        self.listbox.pack(pady=10)
        self.listbox.bind("<Double-1>", lambda e: self.complete_task()) # Doble Clic

        # Botones
        tk.Button(root, text="Añadir", command=self.add_task).pack()
        tk.Button(root, text="Eliminar", command=self.delete_task, fg="red").pack()

    def update_view(self):
        self.listbox.delete(0, tk.END)
        for t in self.manager.tasks:
            txt = f"[OK] {t['text']}" if t['done'] else t['text']
            self.listbox.insert(tk.END, txt)

    def add_task(self):
        self.manager.add(self.entry.get())
        self.entry.delete(0, tk.END)
        self.update_view()

    def complete_task(self):
        idx = self.listbox.curselection()[0]
        self.manager.complete(idx)
        self.update_view()

    def delete_task(self):
        idx = self.listbox.curselection()[0]
        self.manager.delete(idx)
        self.update_view()