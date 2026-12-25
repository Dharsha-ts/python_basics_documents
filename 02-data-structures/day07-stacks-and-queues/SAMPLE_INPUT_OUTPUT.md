# Day 07: Sample Input and Output

This POC uses fixed ticket IDs, so no keyboard input is required.

## Input Data

```python
["T-101", "T-102", "T-103"]
```

The program serves two tickets, then restores the most recently served ticket.

## Expected Output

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
