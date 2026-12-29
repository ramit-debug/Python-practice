from datetime import date


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def read_birth_date(today):
    while True:
        year = read_int("Birth year: ")
        month = read_int("Birth month (1-12): ")
        day = read_int("Birth day: ")
        try:
            birth = date(year, month, day)
        except ValueError:
            print("That date doesn't exist.")
            continue
        if birth > today:
            print("Birth date can't be in the future.")
            continue
        return birth


def birthday_in(birth, year):
    try:
        return date(year, birth.month, birth.day)
    except ValueError:  # 29 February in a non-leap year
        return date(year, 3, 1)


def get_age(birth, today):
    age = today.year - birth.year
    if birthday_in(birth, today.year) > today:
        age -= 1
    return age


def days_until_birthday(birth, today):
    next_birthday = birthday_in(birth, today.year)
    if next_birthday < today:
        next_birthday = birthday_in(birth, today.year + 1)
    return (next_birthday - today).days


def main():
    today = date.today()
    birth = read_birth_date(today)
    print(f"Age: {get_age(birth, today)}")
    days = days_until_birthday(birth, today)
    if days == 0:
        print("Happy birthday!")
    else:
        print(f"Days until your next birthday: {days}")


if __name__ == "__main__":
    main()