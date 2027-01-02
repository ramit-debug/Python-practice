# Python Practice

I'm learning Python by building small programs. This repo holds what I write along the way, one file per project.

## Projects

- `bill_calculator.py`: calculates a household electricity bill from units used, with slab rates, a fixed service charge, and input checks. Runs in a loop until you enter 0.
- `atm.py`: ATM simulator with a 3-attempt PIN check, balance, deposit and withdrawal rules, and input validation. A failed withdrawal ends the session and asks for the PIN again.
- `marks_analyzer.py`: reads marks for a class, then prints the average, highest, lowest, and pass/fail counts. Re-asks on invalid marks.
- `contact_book.py`: contact book using two parallel lists. Add, search, update, delete, and list contacts, with case-insensitive names and 10-digit phone validation.
- `students_records.py`: student record system using a dictionary (name to marks). Add, search, update, delete, show all with grades, and find the class topper.
- `birthday.py`: age and days until your next birthday using datetime.
- `safe_calculator.py`: calculator with error handling using raise.
- `validator.py`: checks phone, username and email formats using regular expressions.

## Running a program

Make sure Python 3 is installed, then run:

    python3 bill_calculator.py
    python3 atm.py 
    python3 marks_analyzer.py
    python3 contact_book.py
    python3 students_records.py
    python3 birthday.py
    python3 safe_calculator.py
    python3 validator.py