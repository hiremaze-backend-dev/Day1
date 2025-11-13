from typing import Dict, Any

def normalize_todo(raw: Dict[str, Any]) -> Dict[str, Any]:
    text = (
        raw.get("task")
        or raw.get("title")
        or raw.get("name")
        or next((v for v in raw.values() if isinstance(v, str)), "<untitled>")
    )

    description = raw.get("description") or raw.get("desc", "")
    done = bool(raw.get("done") or raw.get("completed", False))

    todo_id = None
    if "id" in raw:
        try:
            todo_id = int(raw["id"])
        except (ValueError, TypeError):
            todo_id = None

    return {
        "id": todo_id,
        "task": text,
        "description": description,
        "done": done,
    }
