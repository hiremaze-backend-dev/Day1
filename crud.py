from typing import List, Dict

def list_todos(todos: List[Dict]) -> None:
    if not todos:
        print("No todos yet!")
        return
    for t in todos:
        status = "success" if t.get("done") else "fail"
        desc = f" — {t['description']}" if t.get("description") else ""
        print(f"{t['id']}. {t['task']}{desc} [{status}]")

def _next_id(todos: List[Dict]) -> int:
    if not todos:
        return 1
    return max((t.get("id") or 0) for t in todos) + 1

def create_todo(todos: List[Dict], task: str, description: str = "") -> Dict:
    todo = {
        "id": _next_id(todos),
        "task": task,
        "description": description,
        "done": False,
    }
    todos.append(todo)
    print(f"Created: {task}")
    return todo

def update_todo(todos: List[Dict], todo_id: int, *, task: str = None, description: str = None, done: bool = None) -> bool:
    for t in todos:
        if t.get("id") == todo_id:
            if task is not None:
                t["task"] = task
            if description is not None:
                t["description"] = description
            if done is not None:
                t["done"] = bool(done)
            print(f"Updated Todo #{todo_id}")
            return True
    print(f"Todo with ID {todo_id} not found.")
    return False

def delete_todo(todos: List[Dict], todo_id: int) -> bool:
    before = len(todos)
    todos[:] = [t for t in todos if t.get("id") != todo_id]
    if len(todos) < before:
        print(f"Deleted Todo #{todo_id}")
        return True
    print(f"Todo with ID {todo_id} not found.")
    return False
