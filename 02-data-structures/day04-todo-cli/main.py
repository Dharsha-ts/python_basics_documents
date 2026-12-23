"""Simple in-memory to-do task manager."""


tasks = []


def add_task(title, priority):
    title = title.strip()
    if not title:
        print("Task title cannot be empty.")
        return

    if priority not in (1, 2, 3):
        print("Priority must be 1, 2, or 3.")
        return

    tasks.append({"title": title, "priority": priority, "done": False})
    print("Task added.")


def list_tasks(task_list=None):
    selected_tasks = tasks if task_list is None else task_list

    if not selected_tasks:
        print("No tasks found.")
        return

    for number, task in enumerate(selected_tasks, start=1):
        status = "Done" if task["done"] else "Open"
        print(f"{number}. [{status}] P{task['priority']} {task['title']}")


def get_task_number(prompt):
    try:
        number = int(input(prompt).strip())
    except ValueError:
        print("Please enter a valid task number.")
        return None

    if number < 1 or number > len(tasks):
        print("Task number is out of range.")
        return None

    return number - 1


def complete_task(index):
    if index is None:
        return
    tasks[index]["done"] = True
    print("Task completed.")


def delete_task(index):
    if index is None:
        return
    removed = tasks.pop(index)
    print(f"Deleted: {removed['title']}")


def show_open_tasks():
    open_tasks = [task for task in tasks if not task["done"]]
    list_tasks(open_tasks)


def show_sorted_tasks():
    sorted_tasks = sorted(tasks, key=lambda task: (task["done"], task["priority"]))
    list_tasks(sorted_tasks)


def main():
    while True:
        print("\n1. Add task")
        print("2. List tasks")
        print("3. Complete task")
        print("4. Delete task")
        print("5. Show open tasks")
        print("6. Sort tasks")
        print("7. Exit")

        choice = input("Choose: ").strip()

        if choice == "1":
            title = input("Task title: ").strip()
            try:
                priority = int(input("Priority (1=high, 2=medium, 3=low): ").strip())
            except ValueError:
                print("Priority must be 1, 2, or 3.")
                continue
            add_task(title, priority)
        elif choice == "2":
            list_tasks()
        elif choice == "3":
            complete_task(get_task_number("Task number: "))
        elif choice == "4":
            delete_task(get_task_number("Task number: "))
        elif choice == "5":
            show_open_tasks()
        elif choice == "6":
            show_sorted_tasks()
        elif choice == "7":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")
            continue


if __name__ == "__main__":
    main()
