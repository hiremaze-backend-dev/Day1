# reset_todos.py — clears all saved todos

with open("day1.json", "w", encoding="utf-8") as f:
    f.write("[]")

print("  Cleared day1.json successfully.")
