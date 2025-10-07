class BankAccount("John Doe",1000):
    def _init_(self, account_holder, initial_balance=0):
        self.account_holder = account_holder
        self.balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return f"Deposited ${amount}. Current balance: ${self.balance}"
        else:
            return "Invalid deposit amount."

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            return f"Withdrew ${amount}. Current balance: ${self.balance}"
        else:
            return "Invalid withdrawal amount or insufficient funds."

    def check_balance(self):
        return f"Current balance for {self.account_holder}: ${self.balance}"

# Example usage:
user_account = BankAccount("John Doe", 1000)

#print(user_account.check_balance())
print(user_account.deposit(500))
print(user_account.withdraw(200))
print(user_account.check_balance())
