from storage import load_tasks
from task_ops import add_task, list_tasks, mark_completed, edit_task, delete_task

def menu():
    print("=== To-Do List Manager ===")
    print("1) Add Task")
    print("2) View All Tasks")
    print("3) View Completed Tasks")
    print("4) View Pending Tasks")
    print("5) Mark Task Completed")
    print("6) Edit Task")
    print("7) Delete Task")
    print("0) Exit")

def main():
    tasks = load_tasks()
    while True:
        menu()
        choice = input("Choose option: ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            list_tasks(tasks, "completed")
        elif choice == "4":
            list_tasks(tasks, "pending")
        elif choice == "5":
            mark_completed(tasks)
        elif choice == "6":
            edit_task(tasks)
        elif choice == "7":
            delete_task(tasks)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.\n")

if __name__ == "__main__":
    main()
