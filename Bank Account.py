# # A bank wants to maintain customer account information. Create a class BankAccount with the following attribute:
# (i) account holer
# (ii) account number
# (iii) balance

# Requirements:
# 1. Initialize all attributes using a constructor
# 2. create an object for two customers
# 3. create a method called check between balance to display the account holder and the balance

class BankAccount:
    def __init__(self,account_holder, account_number, balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance
    def display(self):
        print(self.account_holder, self.account_number, self.balance)
    def Check_balance(self):
        print(self.account_holder, self.balance)

a = BankAccount("Madhu", 1213, 1000)
b = BankAccount("Kavi", 2324, 2000)
c = BankAccount("Likitha", 3233, 3000)
a.display()
b.display()
c.display()   
a.Check_balance()
b.Check_balance()
c.Check_balance()
    
