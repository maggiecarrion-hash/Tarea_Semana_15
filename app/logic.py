class TaskManager:
    def __init__(self):
        self.tasks = []

    def add(self, text):
        if text.strip():
            self.tasks.append({"text": text, "done": False})

    def complete(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["done"] = True

    def delete(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)

    def get_tasks(self):
        return self.tasks

    def get_pending(self):
        return [task for task in self.tasks if not task["done"]]

    def get_completed(self):
        return [task for task in self.tasks if task["done"]]