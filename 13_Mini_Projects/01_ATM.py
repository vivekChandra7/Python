
# Atm using Python object-oriented programming


class Atm:
    def __init__(self):
        self.pin = ""
        self.balance = 0
        self.menu()

    def menu(self):
        user_input = input("""
        Hello, how would you like to proceed?
        1. Enter 1 to create a pin
        2. Enter 2 to deposit
        3. Enter 3 to withdraw
        4. Enter 4 to check balance
        5. Enter 5 to exit
        """)
        if user_input == "1":
            self.create_pin()
        elif user_input == "2":
            self.deposit()
        elif user_input == "3":
            self.withdraw()
        elif user_input == "4":
            self.check_balance()
        elif user_input == "5":
            exit()
        else:
            print("Invalid input")
            self.menu()

    def create_pin(self):
        self.pin = input("Enter your pin: ")
        print("Pin created successfully")
        self.menu()

    def deposit(self):
        amount = int(input("Enter amount to deposit: "))
        self.balance += amount
        print("Deposited successfully. Balance:", self.balance)
        self.menu()

    def withdraw(self):
        amount = int(input("Enter amount to withdraw: "))
        if amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print("Withdrawn successfully. Balance:", self.balance)
        self.menu()

    def check_balance(self):
        print("Your balance is:", self.balance)
        self.menu()


sbi = Atm()