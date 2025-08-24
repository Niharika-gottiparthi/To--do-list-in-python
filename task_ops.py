from utils import input_nonempty, input_date
from storage import save_tasks

def next_id(tasks):
    return max((t["id"] for t in tasks), default=0) + 1

def add_task(tasks):
    print("\n== Add Task ==")
    desc = input_nonempty("Description: ")
    due = input_date("Due date (optional): ")
    task = {"id": next_id(tasks), "description": desc, "due_date": due, "completed": False}
    tasks.append(task)
    save_tasks(tasks)
    print("Task added!\n")

def list_tasks(tasks, filter_by=None):
    print("\n== Task List ==")
    for t in tasks:
        if filter_by == "completed" and not t["completed"]:
            continue
        if filter_by == "pending" and t["completed"]:
            continue
        status = "✔ Done" if t["completed"] else "⏳ Pending"
        due = t["due_date"] or "-"
        print(f"[{t['id']}] {t['description']} (Due: {due}) - {status}")
    print()

def mark_completed(tasks):
    tid = int(input("Enter task ID to mark completed: "))
    for t in tasks:
        if t["id"] == tid:
            t["completed"] = True
            save_tasks(tasks)
            print("Task marked completed!\n")
            return
    print("Task not found.\n")

def edit_task(tasks):
    tid = int(input("Enter task ID to edit: "))
    for t in tasks:
        if t["id"] == tid:
            new_desc = input("New description (leave blank to keep): ").strip()
            if new_desc:
                t["description"] = new_desc
            new_due = input("New due date (leave blank to keep): ").strip()
            if new_due:
                try:
                    from utils import parse_date
                    t["due_date"] = parse_date(new_due)
                except ValueError as e:
                    print(e)
            save_tasks(tasks)
            print("Task updated!\n")
            return
    print("Task not found.\n")

def delete_task(tasks):
    tid = int(input("Enter task ID to delete: "))
    for t in tasks:
        if t["id"] == tid:
            tasks.remove(t)
            save_tasks(tasks)
            print("Task deleted!\n")
            return
    print("Task not found.\n")
