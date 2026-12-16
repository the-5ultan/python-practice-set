accNo = 100


class Bank:#This is the class where the core logic is decided for the banking system. It contains methods for depositing, withdrawing, and checking balance.

    def __init__(self):
        global accNo
        self.__accNo = accNo
        accNo += 1
        self.__balance = 0

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False
        self.__balance += amount
        print(f"Deposited {amount}. New balance is {self.__balance}.")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.__balance:#Make sure the user has enough balance to withdraw
            print(f"Insufficient funds. Current balance is {self.__balance}.")
            return False
        self.__balance -= amount
        print(f"Withdrew {amount}. New balance is {self.__balance}.")
        return True


while True:
    print("1: To create account")
    print("2: Sign in")
    print("3: Exit")
    num = int(input("Choose Above Option : "))

    if num == 1:
        account = Bank()
        print(f"Account created successfully. Your account number is {account._Bank__accNo}.")
    elif num == 2:
        acc_no = int(input("Enter your account number: "))
        # Here you would typically check if the account exists and authenticate the user
        # For simplicity, we'll assume the account exists
        account = Bank()
        while True:
            print("1: Deposit")
            print("2: Withdraw")
            print("3: Check Balance")
            print("4: Sign Out")
            choice = int(input("Choose an option: "))
            if choice == 1:
                amount = float(input("Enter deposit amount: "))
                account.deposit(amount)
            elif choice == 2:
                amount = float(input("Enter withdrawal amount: "))
                account.withdraw(amount)
            elif choice == 3:
                print(f"Current balance is {account._Bank__balance}.")
            elif choice == 4:
                print(f"Signed out from account {account._Bank__accNo}.")#this is how we can access private variables
                break
    elif num == 3:
        break
