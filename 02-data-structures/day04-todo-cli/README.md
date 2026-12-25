# Day 04: Lists & List Comprehensions

This lesson teaches Python lists and the compact list comprehension syntax. You will build an in-memory to-do task manager.

## 1. Creating Lists

A list stores an ordered collection of values. Lists can contain strings, numbers, dictionaries, or mixed values.

```python
numbers = [10, 20, 30]
tasks = ["Study", "Practice"]
print(tasks)
```

Expected output:

```text
['Study', 'Practice']
```

Use square brackets `[]`. Lists are mutable, so their contents can change.

Common mistakes:

- Confusing lists with tuples
- Using an index outside the list
- Forgetting that a list can be empty

## 2. List Slicing

Slicing copies part of a list using `start:stop:step`.

```python
numbers = [10, 20, 30, 40, 50]
print(numbers[1:4])
print(numbers[:3])
print(numbers[::-1])
```

Expected output:

```text
[20, 30, 40]
[10, 20, 30]
[50, 40, 30, 20, 10]
```

The stop index is excluded.

Common mistake: Changing the wrong slice because a negative or missing index was misunderstood.

## 3. `append()`

`append()` adds one value to the end of a list.

```python
tasks = ["Study"]
tasks.append("Practice")
print(tasks)
```

Expected output:

```text
['Study', 'Practice']
```

Common mistake: Passing a list of values instead of appending each value separately.

## 4. `extend()`

`extend()` adds all values from another iterable to the end.

```python
tasks = ["Study"]
tasks.extend(["Practice", "Review"])
print(tasks)
```

Expected output:

```text
['Study', 'Practice', 'Review']
```

Unlike `append()`, `extend()` does not add the whole iterable as one nested item.

Common mistake: Using `append(["Practice"])` and receiving a nested list.

## 5. `insert()`

`insert(index, value)` adds a value at a specific position.

```python
tasks = ["Study", "Review"]
tasks.insert(1, "Practice")
print(tasks)
```

Expected output:

```text
['Study', 'Practice', 'Review']
```

An index too large inserts at the end.

Common mistake: Thinking insertion replaces the existing item.

## 6. `pop()`

`pop()` removes and returns an item. Without an index, it removes the last item.

```python
tasks = ["Study", "Practice"]
removed = tasks.pop()
print(removed)
print(tasks)
```

Expected output:

```text
Practice
['Study']
```

Calling `pop()` on an empty list raises `IndexError`.

## 7. `remove()`

`remove()` deletes the first item with a matching value.

```python
tasks = ["Study", "Practice", "Study"]
tasks.remove("Study")
print(tasks)
```

Expected output:

```text
['Practice', 'Study']
```

If no matching value exists, Python raises `ValueError`.

Common mistake: Repeating `remove()` when the value could appear multiple times.

## 8. `sort()` vs `sorted()`

`sort()` changes the original list. `sorted()` returns a new sorted list.

```python
tasks = [3, 1, 2]
tasks.sort()
print(tasks)

numbers = [3, 1, 2]
copy = sorted(numbers)
print(numbers)
print(copy)
```

Expected output:

```text
[1, 2, 3]
[3, 1, 2]
[1, 2, 3]
```

Use `key` and `reverse` for custom sorting.

```python
items = [{"name": "Review", "priority": 3}, {"name": "Study", "priority": 1}]
print(sorted(items, key=lambda item: item["priority"]))
```

Common mistake: Assigning `tasks = tasks.sort()` and receiving `None`.

## 9. Shallow and Deep Copies

A shallow copy creates a new outer list but shares nested objects. A deep copy duplicates nested objects.

```python
from copy import copy, deepcopy

original = [[1, 2], [3]]
shallow = copy(original)
deep = deepcopy(original)

shallow[0].append(9)
print(original)

deep[1].append(8)
print(original)
```

Expected output:

```text
[[1, 2, 9], [3]]
[[1, 2, 9], [3]]
```

The shallow copy shares the nested list, while the deep copy does not.

Common mistakes:

- Assuming `list.copy()` deeply copies nested values
- Modifying shared nested data unexpectedly
- Using deep copy when it is unnecessary

## 10. List Comprehensions

A list comprehension creates a list using a compact loop.

```python
squares = [number * number for number in range(1, 5)]
open_titles = [title for title in ["Study", "Done"] if title != "Done"]

print(squares)
print(open_titles)
```

Expected output:

```text
[1, 4, 9, 16]
['Study']
```

The basic syntax is `[output_expression for item in iterable if condition]`. Comprehensions are useful for filtering and transforming lists.

Common mistakes:

- Including the wrong value in the output expression
- Forgetting the condition part when filtering
- Using a comprehension that is too complex to read

## POC: To-Do Task Manager CLI

The POC stores tasks as dictionaries in a list. It supports adding, listing, completing, deleting, filtering, and sorting tasks.

Example run:

```text
1. Add task
2. List tasks
3. Complete task
4. Delete task
5. Show open tasks
6. Exit
Choose: 1
Task title: Practice lists
Priority (1=high, 2=medium, 3=low): 1
Task added.
```

### How the POC works

1. `tasks` starts as an empty list.
2. `add_task()` appends a dictionary containing title, priority, and completion state.
3. `list_tasks()` uses `enumerate()` to display a user-friendly task number.
4. `get_task_number()` validates menu indexes and prevents negative or out-of-range selections.
5. `complete_task()` changes the selected dictionary's `done` value.
6. `delete_task()` removes a dictionary with `pop()`.
7. `show_open_tasks()` uses a list comprehension to filter incomplete tasks.
8. `sort_tasks()` uses `sorted()` without changing the original list.
9. The menu loop uses `while True`, `continue`, and `break` for repeated or exit actions.

Run it from the repository root:

```powershell
python 02-data-structures/day04-todo-cli/main.py
```
