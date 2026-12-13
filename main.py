from abc import ABC, abstractmethod
import os
from database import get_connection
from getpass import getpass
import bcrypt
import psycopg2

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
        print(f"Account Type: Curret")
        

    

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



while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "8":
        print("Thanks for using PyBank")
        break

    elif choice == "1":
        name = input("Enter your name: ")
        email = input("Enter your email: ")
        password = getpass("Enter password: ")
        password_hash = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt()
        ).decode()
        conn = get_connection()
        cur = conn.cursor()
        try:
            cur.execute("INSERT INTO customers(name, email, password_hash) VALUES(%s, %s, %s) RETURNING customer_id",(name, email, password_hash))
            customer_id = cur.fetchone()[0]
            balance = get_number("Enter initial balance: ")

            print("1. Savings Account")
            print("2. Currentt Account")
            acc_type = input("Select account type: ")

            if balance < 0:
                print("Invalid initial balance!")
                conn.rollback()
                cur.close()
                conn.close()
                continue
            elif acc_type == "1":
                account_type = "Savings"
            elif acc_type == "2":
                account_type = "Current"
            else:
                print("Invalid account type!")
                conn.rollback()
                cur.close()
                conn.close()
                continue
            cur.execute("INSERT INTO accounts(customer_id, balance, account_type) VALUES(%s, %s, %s) RETURNING account_id",(customer_id, balance, account_type))
            acc_no = cur.fetchone()[0]
            conn.commit()
            print("Account created successfully!")
            print("Your account number:", acc_no)
        except Exception as e:
            conn.rollback()
            print("Registration failed!", e)
        finally:
            cur.close()
            conn.close()

            

    elif choice == "2":
        acc_no = get_number("Enter account number: ")
        amount = get_number("Enter deposit amount: ")
        if amount <= 0:
            print("Invalid deposit aamount!")
            continue
        
        conn = get_connection()
        cur = conn.cursor()
        
        try:
            cur.execute("SELECT * FROM accounts WHERE account_id = %s",(acc_no,))
            account = cur.fetchone()
            
            if account is None:
                print("Account not found!")
            else:    
                print("Account Found successfully")
                cur.execute("UPDATE accounts SET balance = balance + %s WHERE account_id = %s", (amount, acc_no))
                cur.execute("INSERT INTO transactions(account_id, transaction_type, amount) VALUES(%s, %s, %s)",(acc_no, "Deposit", amount))
                conn.commit()
                print("Money deposited successfully!")
        except Exception as e:
            conn.rollback()
            print("Deposit failed!", e)
        finally:
            cur.close()
            conn.close()

        

    elif choice == "3":
        acc_no = get_number("Enter account number: ")
        amount = get_number("Enter withdrawl amount: ")

        if amount <= 0:
            print("Invalid withdrawn amount!")
            continue
        conn = get_connection()
        cur = conn.cursor()
        try:
            cur.execute("SELECT * FROM accounts WHERE account_id = %s",(acc_no,))
            account = cur.fetchone()
            
            if account is None:
                print("Account not found!")
            elif amount > account[2]:
                print("Insufficient balance!")
            else:    
                print("Account Found successfully")
                cur.execute("UPDATE accounts SET balance = balance - %s WHERE account_id = %s", (amount, acc_no))
                cur.execute("INSERT INTO transactions(account_id, transaction_type, amount) VALUES(%s, %s, %s)",(acc_no, "Withdrawl", amount))
                conn.commit()
                print("Money withdrawn successfully!")
        except Exception as e:
            conn.rollback()
            print("Withdrawl failed!", e)
        finally:
            cur.close()
            conn.close()
        

        
    elif choice == "4":
        acc_no = get_number("Enter account number: ")
        conn = get_connection()
        cur = conn.cursor()
        try:
            cur.execute("SELECT balance FROM accounts WHERE account_id = %s",(acc_no,))
            account = cur.fetchone()

            if account is None:
                print("Account not found!")
            else:
                print(f"Current balance: Rs.{account[0]}")

        except Exception as e:
            conn.rollback()
            print("failed to fetch details!")
        finally:
            cur.close()
            conn.close()


    elif choice == "5":
        acc_no = get_number("Enter account number: ")
        conn =  get_connection()
        cur = conn.cursor()
        try:
            cur.execute("SELECT transaction_type, amount, transaction_date FROM transactions WHERE account_id = %s",(acc_no,))
            account = cur.fetchall()

            if not account:
                print("No transactions found")
            else:
                for transaction in account:
                    print(f"Type: {transaction[0]}")
                    print(f"Amount: Rs.{transaction[1]}")
                    print(f"Date: {transaction[2]}")
                    print("-" * 35)
        except Exception as e:
            conn.rollback()
            print("failed to fetch details!")
        finally:
            cur.close()
            conn.close()
                 

    elif choice == "6":
        acc_no = get_number("Enter account number: ") 
        conn =  get_connection()
        cur = conn.cursor()
        try:
            cur.execute("SELECT customers.name, customers.email, accounts.account_id, accounts.account_type, accounts.balance FROM customers INNER JOIN accounts ON customers.customer_id = accounts.customer_id WHERE accounts.account_id = %s",(acc_no,))


            account = cur.fetchone()
            if account is None:
                print("Account not found!")
            else:
                print(f"Name: {account[0]}")
                print(f"Email: {account[1]}")
                print(f"Account_id: {account[2]}")
                print(f"Account type: {account[3]}")

            
        except Exception as e:
            conn.rollback()
            print("failed to fetch details!")
        finally:
            cur.close()
            conn.close()
        

    elif choice == "7":
        conn = get_connection()
        cur = conn.cursor()
        try:
            cur.execute(" SELECT COUNT(*) FROM accounts")
            total = cur.fetchone()
            print("-" * 35)
            print(f"Total Accounts: {total[0]}")
            print("-" * 35)
        except Exception as e:
            conn.rollback()
            print("Failed to fetch total accounts!", e)
        finally:
            cur.close()
            conn.close()
        

    else:
        print("Invalid choice! Try again.")

conn = get_connection()
 
conn.close()




