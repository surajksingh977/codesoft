todo_list = []

def add_task():
    task = input("Enter task: ")
    todo_list.append({"task": task, "status": "Pending"})
    print("Task added successfully!")

def view_tasks():
    if not todo_list:
        print("No tasks available.")
        return
    print("\nTo-Do List:")
    for i, t in enumerate(todo_list, start=1):
        print(f"{i}. {t['task']} - {t['status']}")

def update_task():
    view_tasks()
    num = int(input("Enter task number to mark as completed: ")) - 1
    if 0 <= num < len(todo_list):
        todo_list[num]["status"] = "Completed"
        print("Task updated successfully!")
    else:
        print("Invalid task number.")

def delete_task():
    view_tasks()
    num = int(input("Enter task number to delete: ")) - 1
    if 0 <= num < len(todo_list):
        todo_list.pop(num)
        print("Task deleted successfully!")
    else:
        print("Invalid task number.")

while True:
    print("\n--- TO-DO LIST APPLICATION ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Exiting To-Do List. Goodbye!")
        break
    else:
        print("Invalid choice, try again.")
