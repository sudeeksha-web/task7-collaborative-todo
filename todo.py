tasks = []

def show_tasks():
    print("\nTo-Do List:")
    if not tasks:
        print("No tasks available.")
    else:
        for i, task in enumerate(tasks, 0):
            print(f"{i}. {task}")

print("To-Do List Manager")
show_tasks()