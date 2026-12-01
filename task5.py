# Task 5: Bank Account Management
# Level: Intermediate
# Concepts: Encapsulation, public, protected and private attributes.
# Requirements
# 22. Create a BankAccount class.
# 23. Include examples of public, protected (_attribute) and private (__attribute) attributes.
# 24. Keep the account balance private.
# 25. Create methods to deposit, withdraw and check the balance.
# 26. Provide getter/setter-style access where appropriate and validate all balance updates.
# 27. Reject negative deposits and withdrawals greater than the available balance.
class BankAccount:
    def __init__(self,branch,account,balance):
        # pulic
        self.branch=branch
        # protected
        self._account=account
        # private
        self.__balance=balance
    # deposit
    def deposit(self,amount):
        if amount<=0:
            return "Invalid amount you enter"
        else:
            self.__balance += amount
            return self.__balance
    # withdraw
    def withdraw(self,amount):
        if amount<0:
            return "Invalid amount you enter"
        elif amount <self.__balance:
            self.__balance-=amount
            return self.__balance
        else:
            return "Invalid balance"
    # getter
    def get_balance(self):
        return self.__balance
    # setter
    def set_balance(self,amount):
        if amount>=0:
            self.__balance=amount
            return "Balance update sucessfully"
        else:
            return "Balance Invalid!"
user1=BankAccount('satellite',123456,789)
print(user1.deposit(0))
print(user1.withdraw(5))
print("user balance",user1.get_balance())
print(user1.set_balance(2000))
print(user1._account)
print(user1.branch)