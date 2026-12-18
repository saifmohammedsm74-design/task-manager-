# Task Manager

A simple, colourful command-line task manager written in Python.

## Features

- Add a task
- Show all tasks
- Mark a task as completed
- Edit a task
- Delete a task
- Tasks are saved in a `tasks.json` file, so they are still there when you reopen the program
- Colours in the terminal: yellow for pending tasks, green for completed tasks, red for errors

## How to run

1. Install Python 3 from [python.org](https://www.python.org).
2. Download `task_manager.py`.
3. Open a terminal in the same folder and run:

```
python task_manager.py
```

## How it works

- Each task is stored as a dictionary: `{"id": 1, "title": "Buy milk", "done": false}`
- All tasks are kept in a list and saved to a JSON file after every change.
- A menu inside a `while` loop lets the user choose what to do.

## Ideas for the future

- Add due dates and priorities
- Add a search function
- Add tests with `pytest`
- Turn it into a web app

## Note

Built with AI assistance, then studied and extended by me as part of my learning.
