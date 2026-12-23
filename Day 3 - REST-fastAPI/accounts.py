class Accounts:
    def __init__(self, accNo=0, accName="", lastName="", accBalance=0.0, isActive=True):
       self.accNo = accNo
       self.accName = accName
       self.lastName = lastName
       self.accBalance = accBalance
       self.isActive = isActive        

    def withdraw(self, amount):
       if self.isActive and amount <= self.accBalance:
           self.accBalance -= amount
           return True
       return False

    def deposit(self, amount):
       if self.isActive and amount > 0:
           self.accBalance += amount
           return True
       return False

    def get_balance(self):
       return self.accBalance
#   create your first Object of the class Accounts
account1 = Accounts(accNo=12345, accName="John", lastName="Doe", accBalance=10000.0, isActive=True)
account2 = Accounts(accNo=67890, accName="Jane", lastName="Smith", accBalance=5000.0, isActive=True)
account3 = Accounts(accNo=54321, accName="Alice", lastName="Johnson", accBalance=7500.0, isActive=False)
account4 = Accounts(accNo=98765, accBalance=9000, accName="Bob", lastName="Brown", isActive=True)
account5 = Accounts(501,"Drew Berry", "More", 60000, False)
# print(account4.get_balance())  # Output: 9000

print(account1.get_balance())  
deposit_test = account1.deposit(500)  # Output: False (account is inactive)
print(account1.get_balance())  


