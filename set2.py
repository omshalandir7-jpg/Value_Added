import threading
import bankutils                                    # Q8

class Account:
    total_accounts = 0                              # Q9: shared by all accounts

    def __init__(self, balance):                    # Q1: constructor
        self.__balance = balance                    # private
        self.lock = threading.Lock()
        Account.total_accounts += 1

    def get_balance(self):                          # Q3: getter
        return self.__balance

    def set_balance(self, amount):                  # Q3: setter
        if amount < 0:
            raise ValueError("Balance cannot be negative")
        self.__balance = amount

    def deposit(self, amount):                      # Q2
        if amount <= 0:
            raise ValueError("Amount must be positive")
        with self.lock:
            self.set_balance(self.get_balance() + amount)

    def withdraw(self, amount):                     # Q2
        if amount <= 0:
            raise ValueError("Amount must be positive")
        with self.lock:
            if amount > self.get_balance():         # Q5
                raise ValueError("Insufficient balance")
            self.set_balance(self.get_balance() - amount)

    @classmethod
    def get_total_accounts(cls):                    # Q9: class method
        return cls.total_accounts

class Customer:                                     # Q4: delegation
    def __init__(self, name, balance):
        self.name = name
        self.account = Account(balance)             # Customer HAS an Account

    def deposit(self, amount):
        self.account.deposit(amount)
        bankutils.receipt(self.name, "Deposit", amount, self.account.get_balance())

    def withdraw(self, amount):
        try:
            self.account.withdraw(amount)
            bankutils.receipt(self.name, "Withdraw", amount, self.account.get_balance())
        except ValueError as e:
            print(self.name, "- Error:", e)

asha = Customer("Asha", 5000)
ravi = Customer("Ravi", 3000)

asha.deposit(1000)
ravi.withdraw(9000)                                 # fails

t1 = threading.Thread(target=asha.withdraw, args=(2000,))   # Q10
t2 = threading.Thread(target=asha.deposit, args=(500,))
t1.start()
t2.start()
t1.join()
t2.join()

print("Final balance of Asha:", asha.account.get_balance())
print("Total accounts:", Account.get_total_accounts())