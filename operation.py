from data import balance, transactions
from utils import get_amount

def deposit(balance):
    from utils import get_amount

    amount = get_amount("💵 Enter amount to deposit: ")  # Safe input

    balance += amount
    from data import transactions
    transactions.append(f"💵 Deposited: {amount}")

    print("✅ Deposit successful!")
    return balance

def withdraw(balance):
    from utils import get_amount

    amount = get_amount("💸 Enter amount to withdraw: ")  # Safe input

    if amount > balance:
        print("❌ Insufficient balance!")
    else:
        balance -= amount
        from data import transactions
        transactions.append(f"💸 Withdrawn: {amount}")
        print("✅ Withdrawal successful!")
    return balance

def display_balance(balance):
    print(f"💰 Current Balance: {balance}")

def show_statement():
    from data import transactions
    if len(transactions) == 0:
        print("📜 No transactions to display.")
    else:
        print("📜 Transaction Statement:")
        for i in range(len(transactions)):
            print(transactions[i])