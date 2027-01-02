import re

PHONE_PATTERN = r"(98|97)\d{8}"
USERNAME_PATTERN = r"[a-z][a-z0-9_]{2,11}"
EMAIL_PATTERN = r"[a-zA-Z0-9._+-]+@([a-zA-Z0-9-]+\.)+[a-zA-Z0-9-]+"

VALIDATORS = {
    "1": ("phone number", PHONE_PATTERN),
    "2": ("username", USERNAME_PATTERN),
    "3": ("email", EMAIL_PATTERN),
}


def is_valid(pattern, text):
    return bool(re.fullmatch(pattern, text))


def main():
    while True:
        print("\n1 Phone")
        print("2 Username")
        print("3 Email")
        print("0 Exit")

        choice = input("Enter your choice: ").strip()
        if choice == "0":
            print("Goodbye!")
            break

        entry = VALIDATORS.get(choice)
        if entry is None:
            print("Invalid choice. Please enter 1, 2, 3, or 0.")
            continue

        label, pattern = entry
        text = input(f"Enter {label}: ").strip()
        if is_valid(pattern, text):
            print("Valid")
        else:
            print("Invalid")


if __name__ == "__main__":
    main()
