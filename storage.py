import json
import os

DATA_FILE = "tasks.json"

def load_tasks(path: str = DATA_FILE):
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print("[WARN] Failed to load tasks. Starting fresh.")
        return []

def save_tasks(tasks, path: str = DATA_FILE):
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=2)
    except OSError as e:
        print(f"[ERROR] Could not save tasks: {e}")
