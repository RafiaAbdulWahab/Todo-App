# In-Memory Task Manager - Technical Plan

## 1. Data Structure
- An empty Python list will be initialized to store tasks: `tasks = []`.

## 2. Functions
- **`show_menu()`**:
    - Prints the main menu options to the console: (1) Add Task, (2) View Tasks, (3) Delete Task, (4) Exit.
- **`add_task()`**:
    - Prompts the user to enter a new task description.
    - Appends the user's input string to the `tasks` list.
- **`view_tasks()`**:
    - Checks if the `tasks` list is empty. If so, prints a "No tasks" message.
    - If not empty, iterates through the `tasks` list using `enumerate` to display each task with its corresponding index number (e.g., "1. Buy milk").
- **`delete_task()`**:
    - Prompts the user to enter the number of the task to delete.
    - Uses a `try-except` block to handle `ValueError` if the input is not a number.
    - Validates if the provided index is within the bounds of the `tasks` list.
    - If the index is valid, removes the task using `tasks.pop(index)`.
    - If the index is invalid or the input is not a number, it prints an appropriate error message.

## 3. Main Logic
- A `while True` loop will be used to continuously run the application.
- Inside the loop, the `show_menu()` function will be called.
- The user's menu choice will be captured.
- An `if-elif-else` structure will call the corresponding function (`add_task`, `view_tasks`, `delete_task`) based on the user's input.
- If the user selects '4' (Exit), the loop will be terminated with a `break` statement.

## 4. Input Validation
- The main loop will include a `try-except` block to catch `ValueError`.
- When the user is prompted for their menu choice, if they enter a non-numeric value, the `except` block will catch the error and print a message like "Invalid input. Please enter a number." without crashing the application. This same logic will be applied within the `delete_task` function for the task index.
