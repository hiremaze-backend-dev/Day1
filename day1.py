# day1.py — Demonstration of CRUD operations and JSON persistence

from storage import load_todos, save_todos
from crud import list_todos, create_todo, update_todo, delete_todo


def demo_flow():
    todos = load_todos()

    print("\n   Current Todos   ")
    list_todos(todos)

    create_todo(todos, "Learn Python basics", "Finish Day 1 exercises")
    create_todo(todos, "Understand HTTP methods", "GET, POST, PUT/PATCH, DELETE")

    print("\n   After Creation   ")
    list_todos(todos)

    update_todo(todos, 1, done=True)
    delete_todo(todos, 2)

    print("\n   After Updates   ")
    list_todos(todos)

    save_todos(todos)

    print("\nReloading from file...")
    reloaded = load_todos()
    list_todos(reloaded)


if __name__ == "__main__":
    print("    Day 1: Python + REST Basics Demo   ")
    demo_flow()
