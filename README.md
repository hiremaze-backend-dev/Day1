# Day 1 — Python fundamentals & HTTP/REST basics

This small project is a hands-on introduction to the Python features an intern needs for backend work,
plus a quick look at HTTP and JSON.

## Goals for today
- Learn Python basics: variables, lists, dicts, functions, classes, exceptions, and file I/O.
- Understand and use a `venv` virtual environment and `pip`.
- See how JSON serialization works with Python's `json` module.
- Learn the basics of HTTP: requests/responses, common status codes (200, 201, 400, 404, 500),
  and methods (GET, POST, PUT/PATCH, DELETE).
- Understand what CRUD means and what an API is.

## What this repo contains
- `todos_demo.py` — small script demonstrating CRUD in memory and saving to `todos.json`.
- `todos.json` — optional local file to store todos (sample provided).
- `day1_todo_project/app.py` — placeholder for a future HTTP API.
- `.gitignore` and `requirements.txt`

## How to use
1. Create and activate a virtual environment (recommended).
2. Run `python todos_demo.py`.
3. The script will:
   - Load any existing `todos.json`.
   - Create a couple of todos, update one, delete another.
   - Save the final list to `todos.json`.
   - Print each step to the console so you can follow along.

## Learning checklist
- Can you explain what `json.dump` and `json.load` do?
- Can you name the four main CRUD operations and map them to HTTP methods?
- Can you explain why we use a virtual environment for Python projects?
