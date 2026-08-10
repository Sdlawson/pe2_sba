
import datetime
from task import Task

# Attempt to import colorama, fallback to dummy classes if not installed
try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    COLORAMA_AVAILABLE = True
except ImportError:
    COLORAMA_AVAILABLE = False
    class Fore:
        RED = GREEN = YELLOW = CYAN = RESET = ""
    class Style:
        RESET_ALL = ""

def add_task(task_list, title, due_date=None):
    """
    Creates a new Task and adds it to the list.
    Parses string due_dates into datetime.date objects.
    """
    parsed_date = None
    if due_date:
        if isinstance(due_date, str):
            try:
                # Assume format "YYYY-MM-DD"
                parsed_date = datetime.datetime.strptime(due_date, "%Y-%m-%d").date()
            except ValueError:
                print(Fore.RED + "Error: Invalid date format. Please use YYYY-MM-DD. Task not added.")
                return
        elif isinstance(due_date, datetime.date):
            parsed_date = due_date
        else:
            print(Fore.RED + "Error: Invalid due_date type. Task not added.")
            return
            
    new_task = Task(title, parsed_date)
    task_list.append(new_task)
    print(Fore.GREEN + "Task added successfully.")

def complete_task(task_list, index):
    """
    Marks the task at the given index as completed.
    """
    try:
        task = task_list[index]
        task.completed = True
        print(Fore.GREEN + "Task marked as completed.")
    except IndexError:
        print(Fore.RED + "Error: Invalid task index. No task marked as completed.")

def delete_task(task_list, index):
    """
    Removes the task at the given index.
    """
    try:
        deleted_task = task_list.pop(index)
        print(Fore.YELLOW + f"Deleted task: {deleted_task.title}")
    except IndexError:
        print(Fore.RED + "Error: Invalid task index. No task deleted.")

def list_tasks(task_list):
    """
    Prints a formatted list of all tasks.
    Indicates if a task is overdue.
    """
    if not task_list:
        print(Fore.YELLOW + "No tasks found.")
        return

    today = datetime.date.today()
    print("\n" + "="*40)
    print("          TO-DO LIST")
    print("="*40)
    
    for i, task in enumerate(task_list):
        status = "[X]" if task.completed else "[-]"
        overdue_str = ""
        
        # Check if task is overdue (has a due date, not completed, and date is past today)
        if task.due_date and not task.completed:
            if task.due_date < today:
                overdue_str = Fore.RED + " (OVERDUE)" + Style.RESET_ALL
            elif task.due_date == today:
                overdue_str = Fore.YELLOW + " (Due Today)" + Style.RESET_ALL
        
        due_str = f" (due {task.due_date})" if task.due_date else ""
        
        # Color code based on status
        if task.completed:
            task_color = Fore.GREEN
        elif overdue_str:
            task_color = Fore.RED
        else:
            task_color = Fore.CYAN
            
        print(f"{i}: {task_color}{status} {task.title}{due_str}{overdue_str}{Style.RESET_ALL}")
    print("="*40 + "\n")