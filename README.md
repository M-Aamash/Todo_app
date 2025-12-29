# Command-line Todo Application

An in-memory todo application that demonstrates clean, spec-driven Python development.

## Features

This command-line todo application implements all 5 basic todo features:

1. **Add a task** - Create new todo items
2. **Delete a task** - Remove todo items by ID
3. **Update a task** - Modify existing todo item descriptions
4. **View all tasks** - List all current todo items
5. **Mark a task as complete** - Update task completion status

## Installation

This application requires Python 3.6 or higher. No additional dependencies are needed.

## Usage

### Command Mode

Run the application with commands directly:

```bash
python todo_app.py add "Buy groceries"
python todo_app.py list
python todo_app.py complete 1
python todo_app.py update 1 "Buy groceries and cook dinner"
python todo_app.py delete 1
```

### Interactive Mode

Run without arguments to enter interactive mode:

```bash
python todo_app.py
```

Then use commands in the prompt:

```
todo> add Buy groceries
Added task: [○] 1: Buy groceries
todo> list
Todo List:
  [○] 1: Buy groceries
todo> complete 1
Marked task with ID 1 as complete
todo> list
Todo List:
  [✓] 1: Buy groceries
todo> quit
Goodbye!
```

## Available Commands

- `add <description>` - Add a new task
- `delete <id>` - Delete a task by ID
- `update <id> <description>` - Update a task's description
- `list` - View all tasks
- `complete <id>` - Mark a task as complete
- `incomplete <id>` - Mark a task as incomplete
- `help` - Show help information
- `quit` - Exit the application

## Architecture

The application follows clean code principles with a clear separation of concerns:

- `Task` class: Represents a single todo task with ID, description, and completion status
- `TodoManager` class: Handles all business logic for managing tasks in memory
- `TodoApp` class: Manages the command-line interface and user interaction
- Main function: Entry point that initializes and runs the application

## Design Principles

- **Clean Code**: Well-named variables, functions, and classes that clearly express their purpose
- **Modularity**: Separate classes for different responsibilities
- **In-Memory Storage**: Tasks are stored in memory for simplicity and speed
- **Type Hints**: Proper type annotations for better code clarity
- **Error Handling**: Proper validation and error messages for invalid inputs

## Example Usage

```bash
# Add tasks
python todo_app.py add "Complete project proposal"
python todo_app.py add "Review code with team"

# View all tasks
python todo_app.py list

# Mark a task as complete
python todo_app.py complete 1

# Update a task
python todo_app.py update 2 "Review code with senior team members"

# Delete a task
python todo_app.py delete 1
```

## Limitations

- Data is stored in memory only and will be lost when the application exits
- No persistence to file or database
- No authentication or user management