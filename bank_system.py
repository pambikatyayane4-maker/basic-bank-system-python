class Bank():
    def __init__(self, bank_balance, account_no ):
        self.bank_balance=bank_balance
        self.account_no=account_no

    def debit(self,amount):
        self.bank_balance -= amount
        print("Rs",amount," was debited from the account " )
        print("Total bank balance is: ", self.get_balance())

    def credit(self,amount):
        self.bank_balance += amount
        print("Rs", amount, "was credited to the account",)
        print("Total bank balance is:", self.get_balance())

    def get_balance(self):
        return self.bank_balance
    
customer=Bank(100000,78496)

print("actual bank balance:", customer.bank_balance)
print("account number of the customer: ",customer.account_no)
customer.debit(5000)
customer.credit(70000)
print("Final balance:", customer.get_balance())