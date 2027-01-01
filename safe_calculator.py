VALID_OPERATORS = ("+", "-", "*", "/")


def read_float(prompt):
    while True:
        raw = input(prompt).strip()
        if raw.lower().lstrip("+-") in {"nan", "inf", "infinity"}:
            print("Please enter a finite number.")
            continue
        try:
            return float(raw)
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def read_operator():
    valid = ", ".join(VALID_OPERATORS)
    while True:
        choice = input(f"Enter operator ({valid}) or q to quit: ").strip().lower()
        if choice == "q" or choice in VALID_OPERATORS:
            return choice
        print(f"Unknown operator! Choose from {valid} or q.")


def calculate(a, operator, b):
    if operator == "+":
        return a + b
    if operator == "-":
        return a - b
    if operator == "*":
        return a * b
    if operator == "/":
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b
    raise ValueError("Unknown operator.")


def format_number(value):
    if value == 0:
        value = 0.0
    return f"{value:.10g}"


def main():
    while True:
        operator = read_operator()
        if operator == "q":
            print("Thank you!")
            break

        num1 = read_float("Enter first number: ")
        num2 = read_float("Enter second number: ")
        try:
            result = calculate(num1, operator, num2)
        except ValueError as error:
            print(error)
        else:
            print(f"{format_number(num1)} {operator} {format_number(num2)} = {format_number(result)}")


if __name__ == "__main__":
    main()