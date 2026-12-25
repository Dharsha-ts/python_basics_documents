# Day 07: Stacks & Queues

Stacks and queues are data structures that control the order in which items are added and removed. They are useful when a program needs to keep track of pending work, history, or a line of requests.

- A **stack** removes the newest item first: last in, first out (LIFO).
- A **queue** removes the oldest item first: first in, first out (FIFO).

The order rule is the main difference. Both structures can hold the same kind of values.

## 1. Stack: Last In, First Out

Think of a stack of plates: you put a plate on top, and you take the top plate off first. The newest item is called the **top** of the stack.

Python does not need a special stack class for the common single-threaded case. A list works well:

```python
history = []
history.append("opened ticket")
history.append("assigned ticket")

print(history)
print(history[-1])
```

Expected output:

```text
['opened ticket', 'assigned ticket']
assigned ticket
```

`append()` adds to the top. The last list item, at index `-1`, is the top.

## 2. Stack Operations

The common stack operations are:

- **Push**: add an item with `append(item)`.
- **Pop**: remove and return the top item with `pop()`.
- **Peek**: look at the top item without removing it with `stack[-1]`.
- **Check empty**: use `if not stack`.

```python
history = ["opened ticket", "assigned ticket"]

if history:
    print(f"Next to undo: {history[-1]}")
    undone = history.pop()
    print(f"Undone: {undone}")

print(history)
```

Expected output:

```text
Next to undo: assigned ticket
Undone: assigned ticket
['opened ticket']
```

Calling `pop()` on an empty list raises `IndexError`. Check that the stack contains an item before popping when an empty stack is possible.

Appending and popping at the end of a list are typically **O(1)** operations. A stack uses space proportional to the number of stored items, or **O(n)**.

Common mistakes:

- Using `pop(0)` for a stack even though the top is at the end
- Forgetting that `pop()` both removes and returns an item
- Popping from an empty list
- Confusing the first item added with the top item

## 3. Queue: First In, First Out

Think of a line at a service desk: a person joins at the back, and the person at the front is helped first. This is FIFO.

Use `collections.deque` for a queue. It is designed for efficient additions and removals at either end.

```python
from collections import deque

line = deque()
line.append("Asha")
line.append("Bob")
line.append("Chen")

print(line[0])
print(line.popleft())
print(line)
```

Expected output:

```text
Asha
Asha
deque(['Bob', 'Chen'])
```

`append()` adds a new item at the back. `popleft()` removes and returns the item at the front. Index `0` lets you peek at the next item without removing it.

## 4. Queue Operations

The common queue operations are:

- **Enqueue**: add to the back with `append(item)`.
- **Dequeue**: remove from the front with `popleft()`.
- **Peek**: inspect the next item with `queue[0]`.
- **Check empty**: use `if not queue`.

```python
from collections import deque

line = deque(["Asha", "Bob"])

if line:
    print(f"Next customer: {line[0]}")
    served = line.popleft()
    print(f"Serving: {served}")

print(list(line))
```

Expected output:

```text
Next customer: Asha
Serving: Asha
['Bob']
```

Calling `popleft()` on an empty deque raises `IndexError`, so check the queue first when it might be empty.

Adding at the back and removing from the front of a deque are **O(1)** operations. Using a list and `pop(0)` instead shifts the remaining items, which takes **O(n)** time.

Common mistakes:

- Removing from the back with `pop()` when FIFO order is required
- Using `list.pop(0)` for a queue that may grow
- Assuming a queue's newest item should be served first
- Calling `popleft()` when the queue may be empty

## 5. Stack vs. Queue

| Structure | Rule | Add | Remove | Typical use |
| --- | --- | --- | --- | --- |
| Stack | LIFO: newest first | Top / end | Top / end | Undo history |
| Queue | FIFO: oldest first | Back | Front | Waiting line |

Choose based on which item should be processed next:

- Use a stack for undo history, browser back navigation, or tracking nested work.
- Use a queue for customer lines, print jobs, or tasks waiting to be processed.

## 6. Using Both Structures Together

A program can use a queue for pending work and a stack for completed-work history:

1. New work joins the back of the queue.
2. The oldest work is removed from the front and processed.
3. The completed item is pushed onto a history stack.
4. An undo action pops the most recently completed item.

The ticket-desk POC below follows this pattern. Restoring a ticket puts it at the front of the queue so it will be handled next.

## POC: Ticket Desk

The program starts with three support tickets. It serves the first two in FIFO order, records each served ticket in a LIFO history stack, then restores the most recently served ticket to the front of the queue.

Run it from the repository root:

```powershell
python 02-data-structures/day07-stacks-and-queues/main.py
```

Expected output:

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

### Step-by-step state

The right side of the history list is its stack top.

| Operation | Ticket queue, front to back | History stack, bottom to top |
| --- | --- | --- |
| Start | `T-101, T-102, T-103` | empty |
| Serve `T-101` | `T-102, T-103` | `T-101` |
| Serve `T-102` | `T-103` | `T-101, T-102` |
| Restore latest | `T-102, T-103` | `T-101` |

The display function prints history in reverse so the newest action appears first.

### How the POC works

1. `add_ticket()` trims surrounding whitespace, converts the ID to uppercase, and rejects an empty ID.
2. `serve_next_ticket()` checks for an empty queue, removes the oldest ticket with `popleft()`, and pushes it onto the history stack.
3. `restore_last_ticket()` checks for an empty history stack, pops the latest ticket, and places it at the front of the queue with `appendleft()`.
4. `format_queue()` prints tickets from the front to the back.
5. `format_history()` prints the history from the top of the stack to the bottom.
6. The functions return `None` when there is no ticket to serve or restore, and the main program only prints a result when an item was returned.

## Key Takeaways

- A stack is LIFO; a queue is FIFO.
- Use a list as a stack with `append()` and `pop()`.
- Use `collections.deque` as a queue with `append()` and `popleft()`.
- Check for an empty structure before removing an item.
- Choose the structure based on the order in which work must be handled.
