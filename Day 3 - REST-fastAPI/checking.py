from accounts import Accounts
class CheckingAccount(Accounts):
    def __init__(self, accNo=0, accName="", lastName="", accBalance=0.0, isActive=True, isOverdraftEnabled=False):
        super().__init__(accNo, accName, lastName, accBalance, isActive)
        self.isOverdraftEnabled = isOverdraftEnabled

    def withdraw(self, amount):
        if self.isActive and self.isOverdraftEnabled:
            self.accBalance -= amount
            return True
        return False

    def enable_overdraft(self, newValue):
        self.isOverdraftEnabled = newValue


chk1 = CheckingAccount(accNo=202, accName="David", lastName="Clark", accBalance=2000.0)

print(chk1.isOverdraftEnabled)  # Output: False
print(chk1.withdraw(25000))  # Output: False (overdraft not enabled)
print(chk1.get_balance())  # Output: 2000.0

chk1.enable_overdraft(True)
print(chk1.isOverdraftEnabled)  # Output: True
print(chk1.withdraw(25000))  # Output: True (overdraft enabled)
print(chk1.get_balance())  # Output: -23000.0