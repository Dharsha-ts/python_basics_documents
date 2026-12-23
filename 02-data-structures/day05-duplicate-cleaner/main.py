"""Duplicate record cleaner and tag comparison tool."""

from collections import namedtuple


TagDataset = namedtuple("TagDataset", ["name", "tags"])


def clean_records(records):
    cleaned = []

    for record in records:
        value = record.strip().lower()
        if value:
            cleaned.append(value)

    return list(dict.fromkeys(cleaned))


def normalize_tags(raw_tags):
    return {tag.strip().lower() for tag in raw_tags if tag.strip()}


def compare_tags(first_tags, second_tags):
    common = first_tags & second_tags
    first_only = first_tags - second_tags
    second_only = second_tags - first_tags
    combined = first_tags | second_tags

    return common, first_only, second_only, combined


def print_sorted(title, values):
    print(title)
    if not values:
        print("(none)")
        return

    for value in sorted(values):
        print(value)


def main():
    records = [" Alice ", "Bob", "alice", "", "Charlie", "Bob"]
    print("Cleaned records:")
    for record in clean_records(records):
        print(record)

    first = TagDataset("Project", normalize_tags(["Python", " API ", "backend", "python"]))
    second = TagDataset("User", normalize_tags(["python", "testing", "frontend"]))

    common, first_only, second_only, combined = compare_tags(first.tags, second.tags)

    print(f"\nComparing {first.name} and {second.name}")
    print_sorted("Common tags:", common)
    print_sorted(f"Unique to {first.name}:", first_only)
    print_sorted(f"Unique to {second.name}:", second_only)
    print_sorted("Combined tags:", combined)


if __name__ == "__main__":
    main()
