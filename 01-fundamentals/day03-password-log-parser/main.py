"""Password strength validator and log line parser."""


def check_password(password):
    missing = []

    if len(password) < 8:
        missing.append("at least 8 characters")

    if not any(character.isupper() for character in password):
        missing.append("an uppercase letter")

    if not any(character.islower() for character in password):
        missing.append("a lowercase letter")

    if not any(character.isdigit() for character in password):
        missing.append("a digit")

    if not any(not character.isalnum() for character in password):
        missing.append("a special character")

    if len(missing) == 0:
        return "Strong", missing
    if len(missing) <= 2:
        return "Medium", missing
    return "Weak", missing


def parse_log_line(line):
    line = line.strip()
    if not line:
        return None

    parts = line.split(" ", 2)
    if len(parts) < 3:
        return None

    timestamp = parts[0].strip()
    level = parts[1].strip().upper()
    message = parts[2].strip()

    if not timestamp or not level or not message:
        return None

    return {
        "timestamp": timestamp,
        "level": level,
        "message": message,
    }


def main():
    password = input("Enter a password: ").strip()
    if not password:
        print("Password cannot be empty.")
    else:
        strength, missing = check_password(password)
        print(f"Password strength: {strength}")
        if missing:
            print("Missing:", ", ".join(missing))

    log_line = input("Enter a log line: ").strip()
    parsed = parse_log_line(log_line)
    if parsed is None:
        print("Invalid log format. Use: timestamp LEVEL message")
    else:
        print(f"Timestamp: {parsed['timestamp']}")
        print(f"Level: {parsed['level']}")
        print(f"Message: {parsed['message']}")


if __name__ == "__main__":
    main()
