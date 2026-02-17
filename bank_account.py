class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        self.transactions = []

    def check_balance(self):
        print(f"{self.name}'s balance: {self.balance}")
        
    def deposit(self, amount, reason="Deposited"):
        if amount < 0:
            print('Amount cannot be less than 0')
            return
        self.balance += amount
        # This now uses the 'reason' passed by the transfer method
        self.transactions.append({reason: amount})
    
    def withdraw(self, amount, reason="Withdrawn"):
        if amount < 0:
            print('Amount cannot be less than 0')
            return
        
        if self.balance - amount < 1000:
            print(f'Insufficient balance. Minimum 1000 required. Current: {self.balance}')
            return False # Return False so the transfer knows it failed
        
        self.balance -= amount
        self.transactions.append({reason: amount})
        return True

    def transfer(self, other_account, amount):
        # 1. Attempt to withdraw from sender first
        # We pass a specific reason so it doesn't just say "Withdrawn"
        success = self.withdraw(amount, reason=f'Transferred to {other_account.name}')
        
        if success:
            # 2. If withdrawal worked, deposit into the other account
            # We pass "Received from..." as the reason
            other_account.deposit(amount, reason=f'Received from {self.name}')
            print(f"Transfer of {amount} from {self.name} to {other_account.name} successful.")

    def show_transactions(self):
        print(f"--- History for {self.name} ---")
        for txn in self.transactions:
            for label, value in txn.items():
                print(f"{label}: {value}")
                
                
aditya = BankAccount('aditya', 5000)
gargi = BankAccount('gargi', 5000)

aditya.transfer(gargi, 1000)

aditya.deposit(5000)
aditya.show_transactions()
gargi.show_transactions()
aditya.check_balance()
gargi.check_balance()