def find_index(names, name):
    target = name.strip().lower()
    for i in range(len(names)):
        if names[i].strip().lower() == target:
            return i
    return -1


def is_valid_phone(phone):
    return phone.isascii() and phone.isdigit() and len(phone) == 10


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def add_contact(names, phones):
    name = input("Enter the name you want to add: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    if find_index(names, name) != -1:
        print("A contact with this name already exists.")
        return
    phone = input("Enter the contact number: ").strip()
    if not is_valid_phone(phone):
        print("Phone number must be exactly 10 digits.")
        return
    names.append(name)
    phones.append(phone)
    print("Contact added successfully!")


def search_by_name(names, phones):
    name = input("Enter the name you want to search: ").strip()
    found = find_index(names, name)
    if found != -1:
        print(f"Contact saved as {names[found]} found!")
        print("Contact number:", phones[found])
    else:
        print(f"Contact with name {name} not found!")


def update_phone(names, phones):
    name = input("Enter the contact's name you want to update: ").strip()
    found = find_index(names, name)
    if found != -1:
        print("Contact found!")
        print("Current phone number:", phones[found])
        while True:
            phone = input("Enter the new contact number: ").strip()
            if is_valid_phone(phone):
                phones[found] = phone
                print("Contact number updated successfully!")
                print("Updated contact number:", phones[found])
                break
            else:
                print("Enter a valid 10-digit contact number.")
    else:
        print(f"Contact saved as {name} not found")


def delete_contact(names, phones):
    name = input("Enter the contact's name you want to delete: ").strip()
    found = find_index(names, name)
    if found != -1:
        print(f"Contact with saved name {names[found]} and contact number {phones[found]} deleted")
        del names[found]
        del phones[found]
    else:
        print("Contact not found!")


def show_all_contacts(names, phones):
    if not names:
        print("No contacts saved.")
        return
    for i in range(len(names)):
        print(f"{i + 1}. {names[i]} - {phones[i]}")


def main():
    names = []
    phones = []
    while True:
        print("1. Add Contact")
        print("2. Search by name")
        print("3. Update phone number")
        print("4. Delete contact")
        print("5. Show all contacts")
        print("6. Exit")
        choice = read_int("Enter the choice: ")
        if choice == 1:
            add_contact(names, phones)
        elif choice == 2:
            search_by_name(names, phones)
        elif choice == 3:
            update_phone(names, phones)
        elif choice == 4:
            delete_contact(names, phones)
        elif choice == 5:
            show_all_contacts(names, phones)
        elif choice == 6:
            print("Thank you for using this service!")
            break
        else:
            print("Enter a valid choice!!!")


if __name__ == "__main__":
    main()