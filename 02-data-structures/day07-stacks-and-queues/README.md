# Day 07: Stacks & Queues

This lesson introduces two ways to organize data: stacks process the most recently added item first, while queues process the earliest added item first. You will build a small ticket desk using both structures.

## 1. Stack: Last In, First Out

A stack follows LIFO: last in, first out. A Python list can be used as a stack.

```python
history = []
history.append("opened ticket")
history.append("assigned ticket")

print(history[-1])
print(history.pop())
print(history)
```

Expected output:

```text
assigned ticket
assigned ticket
['opened ticket']
```

Use `append()` to push an item and `pop()` to remove the top item. Check that a stack is not empty before popping.

## 2. Queue: First In, First Out

A queue follows FIFO: first in, first out. `collections.deque` supports efficient additions and removals at either end.

```python
from collections import deque

line = deque(["Asha", "Bob"])
line.append("Chen")
print(line.popleft())
print(line)
```

Expected output:

```text
Asha
deque(['Bob', 'Chen'])
```

Use `append()` to add at the back and `popleft()` to serve from the front. Avoid using `list.pop(0)` for large queues because removing the first list item shifts the remaining items.

## 3. Choosing a Structure

- Use a stack for undo history, browser back navigation, or nested function calls.
- Use a queue for customer lines, print jobs, or tasks waiting to be processed.
- A stack and a queue can contain the same values; their removal order is what differs.

## POC: Ticket Desk

The POC keeps incoming support tickets in a FIFO queue. When a ticket is served, it is pushed onto a LIFO service-history stack. The most recently served ticket can be restored to the front of the queue.

Example run:

```text
Ticket queue:
T-101 -> T-102 -> T-103
Served: T-101
Served: T-102
Service history (most recent first):
T-102 -> T-101
Restored: T-102
Ticket queue:
T-102 -> T-103
Service history (most recent first):
T-101
```

### How the POC works

1. `add_ticket()` trims and normalizes a ticket ID before adding it to the queue.
2. `serve_next_ticket()` removes the oldest ticket with `popleft()` and pushes it onto the history stack.
3. `restore_last_ticket()` pops the most recently served ticket and places it at the front of the queue.
4. `format_queue()` and `format_history()` show the structures in processing order.
5. Empty queues and histories are checked before removing items.

Run it from the repository root:

```powershell
python 02-data-structures/day07-stacks-and-queues/main.py
```
