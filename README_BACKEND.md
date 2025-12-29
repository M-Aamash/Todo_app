# CLI Todo Application

This is a command-line todo application implemented using Object-Oriented Programming principles. The application stores tasks in memory and provides a complete set of functionality for managing todo items.

## Project Structure

```
todo-app/
├── backend/
│   ├── __init__.py
│   ├── todo.py          # TodoManager class
│   └── models/
│       ├── __init__.py
│       └── task.py      # Task data model
├── cli/
│   ├── __init__.py
│   └── interface.py     # Command-line interface
├── tests/
│   ├── __init__.py
│   └── test_todo.py     # Test suite
├── specs/
│   ├── __init__.py
│   └── todo_spec.py     # Spec-Kit Plus specifications
├── main.py              # Main entry point
├── README.md
├── requirements.txt
└── pyproject.toml       # For UV package management
```

## Architecture

### Core Components

1. **Task Class** (`backend/models/task.py`):
   - Represents a single todo task
   - Contains ID, description, completion status, and timestamps
   - Provides methods to update state (complete/incomplete, update description)

2. **TodoManager Class** (`backend/todo.py`):
   - Manages collection of Task objects in memory
   - Provides CRUD operations for tasks
   - Handles all business logic for task management

3. **TodoCLI Class** (`cli/interface.py`):
   - Handles command-line interface
   - Supports both command mode and interactive mode
   - Parses user input and displays results

## Features

The application implements all 5 required features:

1. **Add a task** - Create new todo items with unique IDs
2. **Delete a task** - Remove todo items by ID
3. **Update a task** - Modify existing todo item descriptions
4. **View all tasks** - List all current todo items with completion status and timestamps
5. **Mark a task as complete** - Update task completion status (and mark as incomplete)

## Usage

### Command Mode

```bash
python main.py add "Buy groceries"
python main.py list
python main.py complete 1
python main.py update 1 "Buy groceries and cook dinner"
python main.py delete 1
```

### Interactive Mode

```bash
python main.py
```

Then use commands at the prompt:
```
todo> add Buy groceries
todo> list
todo> complete 1
todo> quit
```

### Available Commands

- `add <description>` - Add a new task
- `delete <id>` - Delete a task by ID
- `update <id> <description>` - Update a task's description
- `list` - View all tasks
- `complete <id>` - Mark a task as complete
- `incomplete <id>` - Mark a task as incomplete
- `help` - Show help information
- `quit` - Exit the application

## Testing

The application includes a comprehensive test suite in `tests/test_todo.py` that validates all functionality. Run the tests with:

```bash
python -m pytest tests/test_todo.py -v
```

## Specifications

Formal specifications using Spec-Kit Plus concepts are provided in `specs/todo_spec.py` to document expected behavior of all classes and methods.

## Package Management

The project uses UV-compatible pyproject.toml for package management. Dependencies are listed in requirements.txt.

## Design Principles

- **Object-Oriented Programming**: Clean class design with single responsibility principle
- **Input Validation**: All user inputs are validated with appropriate error handling
- **In-Memory Storage**: Tasks are stored in memory only (as specified)
- **Type Hints**: Proper type annotations for better code clarity
- **Modular Design**: Separate modules for models, business logic, and interface