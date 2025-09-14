tasks = []

def show_menu():
    print("\n----- TO-DO LIST -----")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Done")
    print("4. Delete Task")
    print("5. Exit")

def add_task():
    task = input("Enter new task: ")
    tasks.append({"task": task, "done": False})
    print("✅ Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
        return
    print("\nYour Tasks:")
    for i, t in enumerate(tasks, start=1):
        status = "✔️ Done" if t["done"] else "❌ Not Done"
        print(f"{i}. {t['task']} - {status}")

def mark_done():
    view_tasks()
    try:
        task_no = int(input("Enter task number to mark as done: "))
        if 1 <= task_no <= len(tasks):
            tasks[task_no-1]["done"] = True
            print("✅ Task marked as done!")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number.")

def delete_task():
    view_tasks()
    try:
        task_no = int(input("Enter task number to delete: "))
        if 1 <= task_no <= len(tasks):
            removed = tasks.pop(task_no-1)
            print(f"🗑️ Deleted task: {removed['task']}")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number.")

# Main Program
while True:
    show_menu()
    choice = input("Enter choice (1-5): ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        mark_done()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("👋 Exiting To-Do List. Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")