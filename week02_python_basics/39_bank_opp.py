# Create a class called BankAccount.

# Requirements:
# 1. Accept account_holder and balance.
# 2. Create a method called deposit(amount) to add money.
# 3. Create a method called display_balance() to display the current balance.
# 4. Create one object and deposit ₹2,000.

class BankAccount():

    def __init__(self,account_holder,balance):
        self.account_holder=account_holder
        self.initial_balance=balance
        self.balance=balance
        self.deposit_amount=0
    def deposit(self,amount):
        self.balance=self.balance+amount
        self.deposit_amount=amount
    def display_balance(self):
        print("Account Holder:",self.account_holder)
        print("Initial Balance:",self.initial_balance)
        print("Deposited Amount:", self.deposit_amount)
        print("Current Balance:",self.balance)
account_1=BankAccount("indu",5000)
account_1.deposit(2000)
account_1.display_balance()