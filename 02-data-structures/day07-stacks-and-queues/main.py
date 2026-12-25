"""Ticket desk demonstrating queues and stacks."""

from collections import deque


def add_ticket(queue, ticket):
    ticket_id = ticket.strip().upper()
    if not ticket_id:
        return False

    queue.append(ticket_id)
    return True


def serve_next_ticket(queue, history):
    if not queue:
        return None

    ticket = queue.popleft()
    history.append(ticket)
    return ticket


def restore_last_ticket(queue, history):
    if not history:
        return None

    ticket = history.pop()
    queue.appendleft(ticket)
    return ticket


def format_queue(queue):
    return " -> ".join(queue) if queue else "(empty)"


def format_history(history):
    return " -> ".join(reversed(history)) if history else "(empty)"


def main():
    tickets = deque()
    history = []

    for ticket in ("T-101", "T-102", "T-103"):
        add_ticket(tickets, ticket)

    print("Ticket queue:")
    print(format_queue(tickets))

    for _ in range(2):
        ticket = serve_next_ticket(tickets, history)
        if ticket is not None:
            print(f"Served: {ticket}")

    print("Service history (most recent first):")
    print(format_history(history))

    restored = restore_last_ticket(tickets, history)
    if restored is not None:
        print(f"Restored: {restored}")

    print("Ticket queue:")
    print(format_queue(tickets))
    print("Service history (most recent first):")
    print(format_history(history))


if __name__ == "__main__":
    main()
