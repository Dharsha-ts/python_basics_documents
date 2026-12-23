"""CLI unit and currency converter."""


USD_TO_INR = 83.5


def convert_units(value, source, target):
    source = source.lower()
    target = target.lower()

    if source == "c" and target == "f":
        return value * 9 / 5 + 32
    if source == "f" and target == "c":
        return (value - 32) * 5 / 9

    factors = {
        ("km", "m"): 1000,
        ("m", "km"): 0.001,
        ("kg", "g"): 1000,
        ("g", "kg"): 0.001,
    }

    key = (source, target)
    if key not in factors:
        raise ValueError("Unsupported unit pair")
    return value * factors[key]


def convert_currency(amount, source, target):
    source = source.upper()
    target = target.upper()

    if source == "USD" and target == "INR":
        return amount * USD_TO_INR
    if source == "INR" and target == "USD":
        return amount / USD_TO_INR
    raise ValueError("Supported currency pairs are USD/INR")


def get_non_negative_number(prompt):
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)
            if value < 0:
                print("Please enter a non-negative number.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")


def main():
    print("Unit & Currency Converter")
    print("1. Unit conversion")
    print("2. Currency conversion")

    choice = input("Choose an option: ").strip()

    try:
        if choice == "1":
            value = get_non_negative_number("Value: ")
            source = input("From unit (km/m/kg/g/c/f): ").strip()
            target = input("To unit: ").strip()
            result = convert_units(value, source, target)
            print(f"Result: {result:.2f} {target}")
        elif choice == "2":
            amount = get_non_negative_number("Amount: ")
            source = input("From currency (USD/INR): ").strip()
            target = input("To currency: ").strip()
            result = convert_currency(amount, source, target)
            print(f"Result: {result:.2f} {target.upper()}")
        else:
            print("Invalid option. Choose 1 or 2.")
    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
