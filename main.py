def transaction_summary(transactions):
    total_income = 0
    total_expense = 0

    for transaction in transactions:
        if transaction["type"] == "income":
            total_income += transaction["amount"]
        elif transaction["type"] == "expense":
            total_expense += transaction["amount"]

    net_balance = total_income - total_expense

    return {
        "income": total_income,
        "expense": total_expense,
        "balance": net_balance
    }


# Example Test
transactions = [
    {"type": "income", "amount": 1000},
    {"type": "expense", "amount": 200},
    {"type": "income", "amount": 500}
]

result = transaction_summary(transactions)
print(result)