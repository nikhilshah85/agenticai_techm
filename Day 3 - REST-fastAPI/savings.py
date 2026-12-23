from accounts import Accounts

class SavingsAccount(Accounts):
    def __init__(self, accNo=0, accName="", lastName="", accBalance=0.0, isActive=True, interestRate=0.01):
        super().__init__(accNo, accName, lastName, accBalance, isActive)
        self.interestRate = interestRate

    def apply_interest(self):
        interest = self.accBalance * self.interestRate
        self.accBalance += interest
        return interest



# Example usage:
savings_account = SavingsAccount(accNo=101, accName="Charlie", lastName="Brown", accBalance=1000.0, interestRate=0.02)


# check balance before applying interest
print(savings_account.get_balance())  # Output: 1000.0
interest_earned = savings_account.apply_interest()


# check balance after applying interest
print(savings_account.get_balance())  # Output: 1020.0


print(savings_account.deposit(3000))

# check balnce after deposit
print(savings_account.get_balance())  # Output: 4020.0


