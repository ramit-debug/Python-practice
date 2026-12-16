CORRECT_PIN = 1234


def deposit(balance, amount):
    return balance + amount


def withdraw(balance, amount):
    return balance - amount


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def main():
    balance = 5000

    while True:
        remaining_attempts = 3

        while remaining_attempts > 0:
            pin = read_int("Enter your pin: ")

            if pin != CORRECT_PIN:
                remaining_attempts -= 1
                print("Wrong pin entered! Try again")
                print("Remaining attempts:", remaining_attempts)

                if remaining_attempts == 0:
                    print("Your card is blocked! Contact nearest branch")
                    return
            else:
                print("Correct PIN! Welcome.")
                break

        while True:
            print("---------------------")
            print("1 Check Balance")
            print("2 Deposit")
            print("3 Withdraw")
            print("4 Exit")
            print("---------------------")

            choice = read_int("Enter your selection: ")

            if choice == 1:
                print("Your balance is Rs", balance)
            elif choice == 2:
                amount = read_int("Enter how much you want to deposit: ")
                if amount <= 0:
                    print("Deposit amount must be greater than 0!")
                    print("Deposit failed!!")
                else:
                    balance = deposit(balance, amount)
                    print(f"Your current balance after depositing {amount} is Rs", balance)
            elif choice == 3:
                amount = read_int("Enter amount of money you want to withdraw: ")
                error = None
                if amount <= 0:
                    error = "Only positive withdrawal can be done, not zero or negative!"
                elif amount % 100 != 0:
                    error = "Withdrawal can only be done in a multiple of 100!"
                elif amount > balance:
                    error = "Your withdrawal amount exceeded your current balance."

                if error:
                    print(error)
                    print("Withdrawal failed!! For security, your session has ended.")
                    break
                balance = withdraw(balance, amount)
                print(f"Your balance after withdrawing {amount} is Rs", balance)
            elif choice == 4:
                print("Thanks for using this service")
                return
            else:
                print("Enter a valid option!")


if __name__ == "__main__":
    main()
