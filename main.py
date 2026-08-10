
import os
import csv
import datetime
from task import Task
import todolist

DATA_FILE = "tasks.csv"

def load_tasks():
    """
    Loads tasks from a CSV file if it exists.
    Reconstructs Task objects and returns them as a list.
    """
    tasks = []
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', newline='') as file:
                reader = csv.reader(file)
                for row in reader:
                    if not row: continue  # Skip empty rows
                    
                    title = row[0]
                    due_date_str = row[1] if len(row) > 1 else ""
                    completed_str = row[2] if len(row) > 2 else "False"
                    
                    # Parse due date
                    due_date = None
                    if due_date_str:
                        try:
                            due_date = datetime.datetime.strptime(due_date_str, "%Y-%m-%d").date()
                        except ValueError:
                            pass  # Ignore invalid dates in file
                            
                    # Parse completed status
                    completed = (completed_str == "True")
                    
                    tasks.append(Task(title, due_date, completed))
            print("Successfully loaded saved tasks.")
        except IOError as e:
            print(f"Error loading tasks: {e}")
    return tasks

def save_tasks(tasks):
    """
    Saves the current list of tasks to a CSV file.
    """
    try:
        with open(DATA_FILE, 'w', newline='') as file:
            writer = csv.writer(file)
            for task in tasks:
                due_str = task.due_date.strftime("%Y-%m-%d") if task.due_date else ""
                writer.writerow([task.title, due_str, task.completed])
        print("Tasks saved successfully.")
    except IOError as e:
        print(f"Error saving tasks: {e}")

def main():
    """
    Main loop for the text-based user interface.
    """
    task_list = load_tasks()
    
    while True:
        print("\n--- Personal To-Do List Manager ---")
        print("(A) Add a new task")
        print("(C) Mark a task as completed")
        print("(D) Delete a task")
        print("(L) List all tasks")
        print("(Q) Quit")
        
        choice = input("Choose an option: ").strip().upper()
        
        if choice == 'A':
            title = input("Enter task title: ")
            due_date_str = input("Enter due date (YYYY-MM-DD) or leave blank: ").strip()
            # Pass the string directly to add_task; it handles parsing and validation
            todolist.add_task(task_list, title, due_date_str if due_date_str else None)
            
        elif choice == 'C':
            todolist.list_tasks(task_list)
            try:
                idx = int(input("Enter the index of the task to complete: "))
                todolist.complete_task(task_list, idx)
            except ValueError:
                print("Error: Invalid input. Please enter a number.")
                
        elif choice == 'D':
            todolist.list_tasks(task_list)
            try:
                idx = int(input("Enter the index of the task to delete: "))
                todolist.delete_task(task_list, idx)
            except ValueError:
                print("Error: Invalid input. Please enter a number.")
                
        elif choice == 'L':
            todolist.list_tasks(task_list)
            
        elif choice == 'Q':
            # Prompt to save before quitting
            save_choice = input("Do you want to save your tasks before quitting? (y/n): ").strip().lower()
            if save_choice == 'y':
                save_tasks(task_list)
            print("Goodbye!")
            break
            
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()