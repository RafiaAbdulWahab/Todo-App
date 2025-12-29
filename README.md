# In-Memory Task Manager (GIAIC Hackathon 2)

This is a simple, command-line-based Task Manager application created as part of the GIAIC Hackathon 2.

## Features
- Add tasks
- View tasks
- Delete tasks
- In-memory storage (tasks are not saved between sessions)

## How to Run
1. Open a terminal or command prompt.
2. Navigate to the root directory of the project.
3. Run the following command:
   ```
   python main.py
   ```

## How to Test
1. Run the application using the instructions above.
2. **Test Add Task:**
   - Choose option `1`.
   - Enter a task description (e.g., "Buy milk").
   - Verify that you see a success message.
3. **Test View Tasks:**
   - Choose option `2`.
   - Verify that you see the task you just added.
4. **Test Delete Task:**
   - Choose option `3`.
   - Enter the number of the task you want to delete.
   - Verify that you see a success message.
   - Use the `View Tasks` option again to confirm that the task has been removed.
5. **Test Invalid Inputs:**
   - Try entering a letter instead of a number for the menu choice.
   - Try entering a non-existent task number to delete.
   - Verify that the application handles these errors gracefully without crashing.
6. **Test Exit:**
   - Choose option `4`.
   - Verify that the application exits.
