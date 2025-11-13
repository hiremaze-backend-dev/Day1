import json
import os
from typing import List, Dict
from models import normalize_todo

FILENAME = "day1.json"

def load_todos() -> List[Dict]:
    if not os.path.exists(FILENAME):
        print(f"{FILENAME} not found — starting empty.")
        return []

    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            raw = json.load(f)
    except json.JSONDecodeError:
        print("Invalid JSON — starting empty.")
        return []
    except Exception as e:
        print("Error loading file:", e)
        return []

    if not isinstance(raw, list):
        print("Unexpected JSON format — starting empty.")
        return []

    todos = [normalize_todo(item) for item in raw if isinstance(item, dict)]

    existing_ids = {t["id"] for t in todos if isinstance(t["id"], int)}
    next_id = 1
    for t in todos:
        if t["id"] is None:
            while next_id in existing_ids:
                next_id += 1
            t["id"] = next_id
            existing_ids.add(next_id)
            next_id += 1

    print(f"Loaded {len(todos)} todos from {FILENAME}")
    return todos


def save_todos(todos: List[Dict]) -> None:
    try:
        with open(FILENAME, "w", encoding="utf-8") as f:
            json.dump(todos, f, indent=2, ensure_ascii=False)
        print(f"Saved {len(todos)} todos to {FILENAME}")
    except Exception as e:
        print("Error saving todos:", e)
