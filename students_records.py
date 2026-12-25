def get_grade(mark):
    if mark >= 80:
        return "A"
    elif mark >= 60:
        return "B"
    elif mark >= 40:
        return "C"
    else:
        return "F"


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def read_marks():
    while True:
        mark = read_int("Enter marks: ")
        if 0 <= mark <= 100:
            return mark
        print("Marks should be between 0 and 100.")


def read_name():
    return input("Enter name: ").strip().lower()


def add_student(records):
    name = read_name()
    if name == "":
        print("Name cannot be empty.")
        return
    if name in records:
        print("Name already exists.")
        return
    records[name] = read_marks()
    print("Student added.")


def search_student(records):
    name = read_name()
    if name not in records:
        print("Student not found.")
        return
    mark = records[name]
    print(f"{name.title()}: {mark}, grade {get_grade(mark)}")


def update_marks(records):
    name = read_name()
    if name not in records:
        print("Student not found.")
        return
    records[name] = read_marks()
    print(f"Marks updated. Grade: {get_grade(records[name])}")


def delete_student(records):
    name = read_name()
    if name not in records:
        print("Student not found.")
        return
    del records[name]
    print("Student deleted.")


def show_all(records):
    if not records:
        print("No records yet.")
        return
    for name, mark in records.items():
        print(f"{name.title()}: {mark}, grade {get_grade(mark)}")


def find_topper(records):
    topper = None
    top_mark = -1
    for name, mark in records.items():
        if mark > top_mark:
            topper = name
            top_mark = mark
    return topper


def show_topper(records):
    topper = find_topper(records)
    if topper is None:
        print("No records yet.")
        return
    print(f"Topper: {topper.title()} with {records[topper]}")


def main():
    records = {}
    while True:
        print("\n1. Add student")
        print("2. Search student")
        print("3. Update marks")
        print("4. Delete student")
        print("5. Show all")
        print("6. Show class topper")
        print("0. Exit")
        choice = read_int("Enter your choice: ")
        if choice == 1:
            add_student(records)
        elif choice == 2:
            search_student(records)
        elif choice == 3:
            update_marks(records)
        elif choice == 4:
            delete_student(records)
        elif choice == 5:
            show_all(records)
        elif choice == 6:
            show_topper(records)
        elif choice == 0:
            print("Thank you for using.")
            break
        else:
            print("Enter a valid choice.")


if __name__ == "__main__":
    main()