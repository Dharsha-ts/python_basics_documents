"""Simple ATM menu simulator."""


CORRECT_PIN = "1234"


def read_positive_amount(prompt):
    text = input(prompt).strip()

    try:
        amount = float(text)
        if amount <= 0:
            print("Amount must be greater than zero.")
            return None
        return amount
    except ValueError:
        print("Please enter a valid number.")
        return None


def authenticate():
    for attempt in range(1, 4):
        entered_pin = input("Enter PIN: ").strip()
        if entered_pin == CORRECT_PIN:
            print("Login successful.")
            return True

        remaining = 3 - attempt
        if remaining > 0:
            print(f"Incorrect PIN. {remaining} attempt(s) remaining.")
    else:
        print("Account locked. Too many incorrect attempts.")
        return False


def placeholder_action():
    pass


def main():
    balance = 5000.0

    if not authenticate():
        return

    while True:
        print("\nATM Menu")
        print("1. Check balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            print(f"Current balance: {balance:.2f}")
        elif choice == "2":
            amount = read_positive_amount("Enter deposit amount: ")
            if amount is None:
                continue
            balance = balance + amount
            print(f"New balance: {balance:.2f}")
        elif choice == "3":
            amount = read_positive_amount("Enter withdrawal amount: ")
            if amount is None:
                continue
            if amount > balance:
                print("Insufficient balance.")
            else:
                balance = balance - amount
                print(f"New balance: {balance:.2f}")
        elif choice == "4":
            placeholder_action()
            print("Thank you for using the ATM.")
            break
        else:
            print("Invalid option. Choose 1 to 4.")
            continue


if __name__ == "__main__":
    main()
