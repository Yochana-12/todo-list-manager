tasks = []

def add_task():
    task = input("Enter a task: ")
    tasks.append(task)
    print("Task added successfully!")

def show_menu():
    print("\n--- To-Do List Manager ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

show_menu()
choice = input("Enter your choice: ")

if choice == "1":
    add_task()