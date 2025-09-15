# Personal Expense Tracker

expenses = []

def add_expense():
    item = input("Enter Item: ")
    amount = float(input("Enter Amount: "))
    category = input("Enter Category (Food/Travel/Other): ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print("✅ Expense Added!\n")

def view_expenses():
    total = 0
    for e in expenses:
        print(f"Item: {e['item']}, Amount: {e['amount']}, Category: {e['category']}")
        total += e['amount']
    print(f"\n💰 Total Expenses: {total}\n")

while True:
    print("===== Personal Expense Tracker =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        break
    else:
        print("❌ Invalid Choice!\n")
