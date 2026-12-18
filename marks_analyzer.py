PASS_MARK = 40

def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def average(marks):
    if not marks:
        return 0
    total = 0
    for mark in marks:
        total = total + mark
    return total / len(marks)

def count_passed(marks, pass_mark):
    count = 0
    for mark in marks:
        if mark >= pass_mark:
            count += 1
    return count

def main():
    while True:
        n = read_int("Enter number of students: ")
        if n >= 0:
            break
        print("Number of students cannot be negative!")

    if n == 0:
        print("No students to analyze.")
        return

    marks = []
    for i in range(n):
        while True:
            mark = read_int(f"Enter marks for student {i + 1}: ")
            if 0 <= mark <= 100:
                marks.append(mark)
                break
            print("Invalid marks! Marks must be between 0 and 100.")

    passed = count_passed(marks, PASS_MARK)
    print("No. of students:", len(marks))
    print(f"Average: {average(marks):.2f}")
    print("Highest marks:", max(marks))
    print("Lowest marks:", min(marks))
    print("No. of students passed:", passed)
    print("No. of students failed:", len(marks) - passed)

if __name__ == "__main__":
    main()