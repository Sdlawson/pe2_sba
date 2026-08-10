
import datetime

class Task:
    """
    Represents a single to-do task.
    """
    def __init__(self, title, due_date=None, completed=False):
        """
        Initializes a Task object.
        
        Args:
            title (str): The description of the task.
            due_date (datetime.date, optional): The due date of the task. Defaults to None.
            completed (bool, optional): The completion status. Defaults to False.
        """
        self.title = title
        self.due_date = due_date
        self.completed = completed

    def __str__(self):
        """
        Returns a well-formatted string representation of the task.
        Example: "[X] Submit assignment (due 2025-03-10)"
        """
        status = "[X]" if self.completed else "[-]"
        due_str = f" (due {self.due_date})" if self.due_date else ""
        return f"{status} {self.title}{due_str}"