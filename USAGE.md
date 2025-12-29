# Todo Application Usage Examples

## Command Mode Examples

### Add tasks
```bash
python todo_app.py add "Buy groceries"
python todo_app.py add "Walk the dog"
```

### List all tasks
```bash
python todo_app.py list
```

### Mark a task as complete
```bash
python todo_app.py complete 1
```

### Update a task
```bash
python todo_app.py update 2 "Walk the dog and cat"
```

### Delete a task
```bash
python todo_app.py delete 1
```

### Mark a task as incomplete
```bash
python todo_app.py incomplete 1
```

## Interactive Mode

Run without arguments to enter interactive mode:
```bash
python todo_app.py
```

Then use commands at the prompt:
```
todo> add Buy groceries
todo> list
todo> complete 1
todo> update 2 Walk the dog and cat
todo> delete 1
todo> quit
```

## Help

Get help with:
```bash
python todo_app.py help
```