class BankAccount:
    bank_name = "WHY Bank"
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        print(f"Added ${amount} to the balance.")

    def withdraw(self, amount):
        self.balance -= amount
        print(f"Withdrew ${amount} from the balance. New Balance: ${self.balance}")
        if amount > self.balance:
            print("Insufficient funds for this withdrawal.")
        else:
            self.balance -= amount
            print(f"Withdrew ${amount} from the balance. New Balance: ${self.balance}")

    def show_balance(self):
        print(f"{self.owner}, your balance is ${self.balance}")

account = BankAccount("you", 100)
print(f"Welcome to {BankAccount.bank_name}, {account.owner}. Your starting balance is ${account.balance}.")
account.deposit(50)
account.withdraw(30)