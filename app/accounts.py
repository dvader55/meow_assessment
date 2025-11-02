class Account:
    def __init__(self, name, acc_no, balance):
        self.name = name
        self.account_no = acc_no
        self.balance = balance
        self.transaction_history = []
    
    def add_transaction(self, transaction_type, amount, related_account, new_balance):
        self.transaction_history.append({
            "type": transaction_type,  # "withdraw", "deposit", "account_cretion"
            "amount": amount,
            "related_account": related_account,
            "new_balance": new_balance
        })


class Accounts:
    def __init__(self):
        self.accounts = {}
    
    def create_account(self, name, acc_no, amount):
        
        if not name or not acc_no:
            return {
                "error": "Name and account number are required"
            }, 400
        
        if not isinstance(amount, (int, float)) or amount < 0:
            return {
                "error": "Amount must be a non-negative number"
            }, 400
        
        if acc_no in self.accounts:
            return {
                "error": "Account already exists"
            }, 409
        
        try:
            account = Account(name, acc_no, amount)
            self.accounts[acc_no] = account
            account.add_transaction("account_creation", amount, acc_no, account.balance)
            return {
                "status": "success",
                "message": "Account created successfully",
                "account_no": acc_no,
                "name": name,
                "balance": amount
            }, 201
        except Exception as e:
            return {
                "error": f"Failed to create account: {str(e)}"
            }, 500
    
    def get_account(self, acc_no):
        
        if acc_no not in self.accounts:
            return {
                "error": "Account not found"
            }, 404
        
        account = self.accounts[acc_no]
        return {
            "account_no": acc_no,
            "name": account.name,
            "balance": account.balance
        }, 200
    
    
    def get_transfer_history(self, acc_no):
        if acc_no not in self.accounts:
            return {
                "error": "Account not found"
            }, 404
        
        account = self.accounts[acc_no]
        return {
            "account_no": acc_no,
            "name": account.name,
            "current_balance": account.balance,
            "transactions": account.transaction_history
        }, 200
    
    def transfer_balance(self, acc1, acc2, amount):
        
        if not acc1 or not acc2:
            return {
                "error": "Both account numbers are required"
            }, 400
        
        if not isinstance(amount, (int, float)) or amount <= 0:
            return {
                "error": "Amount must be a positive number"
            }, 400
        
        if acc1 == acc2:
            return {
                "error": "Cannot transfer to the same account"
            }, 400
        
        if acc1 not in self.accounts:
            return {
                "error": f"Source account {acc1} not found"
            }, 404
        
        if acc2 not in self.accounts:
            return {
                "error": f"Destination account {acc2} not found"
            }, 404
        
        account1 = self.accounts[acc1]
        account2 = self.accounts[acc2]
        
        if account1.balance < amount:
            return {
                "error": "Insufficient balance",
                "current_balance": account1.balance,
                "requested_amount": amount
            }, 400
        
        try:
            account1.balance -= amount
            account2.balance += amount
            
            account1.add_transaction("withdraw", amount, acc2, account1.balance)
            account2.add_transaction("deposit", amount, acc1, account2.balance)
            
            return {
                "status": "success",
                "message": "Transfer completed successfully",
                "from_account": acc1,
                "to_account": acc2,
                "amount": amount,
                "from_balance": account1.balance,
                "to_balance": account2.balance
            }, 200
        except Exception as e:
            account1.balance += amount
            account2.balance -= amount
            return {
                "error": f"Transfer failed: {str(e)}"
            }, 500

