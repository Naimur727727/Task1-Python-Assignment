
transactions = [
    ("Food", 500),
    ("Transport", 200),
    ("Food", 300),
    ("Shopping", 1000),
    ("Transport", 150)
]

def calculate_expense(transactions_list):
    expense_dict = {}

    for category, amount in transactions_list:
        if category in expense_dict:
            expense_dict[category] += amount
        else:
            expense_dict[category] = amount

    return expense_dict


def find_highest_expense(expense_dict):
    highest_category = max(expense_dict, key=expense_dict.get)
    return highest_category

expense_summary = calculate_expense(transactions)
highest_expense_category = find_highest_expense(expense_summary)

print("Expense Summary:", expense_summary)
print("Category with Highest Expense:", highest_expense_category)