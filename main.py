from abc import ABC, abstractmethod
import json
import os

class BankAccount(ABC):
    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def check_balance(self):
        pass

    @abstractmethod
    def account_details(self):
        pass

    def __init__(self, name, account_number, balance = 0 ):
        self.name = name
        self.account_number = account_number
        self.__balance = balance
        BankAccount.total_account += 1
        self.transactions = []


    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts 

    @staticmethod
    def is_valid_amount(amount):
        return amount > 0


    total_account = 0

    def get_balance(self):
        return self.__balance
    def set_balance(self, amount):
        self.__balance = amount

    def add_transactions(self, transaction_type, amount):
        transactions = {"type": transaction_type,
                        "amount": amount,
                        "balance": self.get_balance()
                        }
        self.transactions.append(transactions)
    def show_transaction(self):
        for t in self.transactions:
            print(t["type"])
            print(t["amount"])
            print(t["balance"])

class SavingAccount(BankAccount):
    def deposit(self, amount):
        if self.is_valid_amount(amount):
            self.set_balance(self.get_balance() + amount)
            self.add_transactions("Deposit", amount)
            print("Amount successfully added")
        else:
            print("Invalid amount")
    def withdraw(self, amount):
        if amount > self.get_balance():
            print("Insufficient Balance")
        elif amount <= 0:
            print("Invalid amount")
        else:
            self.set_balance(self.get_balance() - amount)
            self.add_transactions("Withdrawal", amount)
            print("Amount successfully withdrawn")

    def check_balance(self):
        print(F"Available balance: {self.get_balance()}")

    def account_details(self):
        print("---------Account Details---------")
        print(F"Name: {self.name}")
        print(f"Account Number: {self.account_number}")
        print(f"Account Type: Savings")

class CurrentAccount(BankAccount):
    def deposit(self, amount):
        if self.is_valid_amount(amount):
            self.set_balance(self.get_balance() + amount)
            self.add_transactions("Deposit", amount)
            print("Amount successfully added")    
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount")
        elif self.get_balance() - amount < -5000:
            print("Overdraft limit exceeded")

        else:
            self.set_balance(self.get_balance() - amount)
            self.add_transactions("Withdrawal", amount)
            print("Amount successfully withdrawn")



    def check_balance(self):
        print(F"Available balance: {self.get_balance()}")

    def account_details(self):
        print("---------Account Details---------")
        print(F"Name: {self.name}")
        print(f"Account Number: {self.account_number}")
        print(f"Account Type: Current")
        

    

def show_menu():
    print("\n====== PYBANK ======")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Transactions History")
    print("6. Account Details")
    print("7. Total Accounts")
    print("8. Exit")

accounts = {}

def get_number(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Please enter a Valid number!")

def save_accounts():
    data = []
    for acc in accounts.values():
        account_data = {
            "name": acc.name, 
            "account_number": acc.account_number,
            "balance": acc.get_balance(),
            "type": type(acc).__name__,
            "transactions": acc.transactions
        }
        data.append(account_data)
    with open("accounts.json", "w") as file:
        json.dump(data, file, indent=4)

def load_accounts():
    if not os.path.exists("accounts.json"):
        return

    with open("accounts.json", "r") as file:
        data = json.load(file)

    for item in data:
        if item["type"] == "SavingAccount":
            acc = SavingAccount(
                item["name"],
                item["account_number"],
                item["balance"]
            )

        elif item["type"] == "CurrentAccount":
            acc = CurrentAccount(
                item["name"],
                item["account_number"],
                item["balance"]
            )

        else:
            continue

        acc.transactions = item["transactions"]
        accounts[acc.account_number] = acc


load_accounts()
while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "8":
        print("Thanks for using PyBank")
        break

    elif choice == "1":
        name = input("Enter your name: ")
        acc_no = get_number("Enter account number: ")
        balance = get_number("Enter initial balance: ")

        print("1. Savings Account")
        print("2. Currentt Account")
        acc_type = input("Select account type: ")

        if acc_no in accounts:
            print("Account already exists!")
        elif balance < 0:
            print("Invalid initial balance!")
        elif acc_type == "1":
            accounts[acc_no] = SavingAccount(name, acc_no, balance)
            save_accounts()
            print("Saving account created successfully") 
        elif acc_type == "2":
            accounts[acc_no] = CurrentAccount(name, acc_no, balance)
            save_accounts()
            print("Current account created successfully") 
        else:
            print("Please enter Vlid account type (1/2)")

    elif choice == "2":
        acc_no = get_number("Enter account number: ")

        if acc_no in accounts:
            amount = get_number("Enter deposit amount: ")
            accounts[acc_no].deposit(amount)
            save_accounts()

        else:
            print("Account not found! ")

    elif choice == "3":
        acc_no = get_number("Enter account number: ")

        if acc_no in accounts:
            amount = get_number("Enter withdraw amount: ")
            accounts[acc_no].withdraw(amount)
            save_accounts()
        else:
            print("Account not found! ")

    elif choice == "4":
        acc_no = get_number("Enter account number: ")

        if acc_no in accounts:
            accounts[acc_no].check_balance()
        else:
            print("Account not found! ")

    elif choice == "5":
        acc_no = get_number("Enter account number: ")
        if acc_no in accounts:
            accounts[acc_no].show_transaction()

        else:
            print("Account not found! ")

    elif choice == "6":
        acc_no = get_number("Enter account number: ")
        
        if acc_no in accounts:
             accounts[acc_no].account_details()

        else:
            print("Account not found! ")

    elif choice == "7":
        print("Total accounts:", BankAccount.get_total_account())

    else:
        print("Invalid choice! Try again.")






