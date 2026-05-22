from expense import Expense
import calendar
import datetime
import os




def main():
    expense_file_path = "expenses.csv"
    budget = 2000

    while True:
        print("\n" + "=" * 50)
        print("💰 PERSONAL EXPENSE TRACKER SYSTEM 💰")
        print("=" * 50)
        
        print(f"📂 Expense File: {expense_file_path}")

        print("1. Add Expense")
        print("2. View Summary")
        print("3. Exit")

        choice = input("Enter your choice: ")
        
        if not choice.isdigit():
            print("❌ Please enter a valid number.")
            continue

        if choice == "1":
            expense = get_user_expense()

            if expense is not None:
                save_expense_to_file(expense, expense_file_path)

        elif choice == "2":
            summarize_expenses(expense_file_path, budget)

        elif choice == "3":
            print("👋 Exiting Expense Tracker. Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please try again.")


def get_user_expense():
    print(f"🎯 Getting User Expense")
    
    expense_name = input("Enter expense name: ")
    
    if expense_name.strip() == "":
        print("❌ Expense name cannot be empty.")
        return None
    
    try:
        expense_amount = float(input("Enter expense amount: "))
        
        if expense_amount <= 0:
            print("❌ Amount must be greater than 0.")
            return None
    
    except ValueError:
        print("❌ Please enter a valid number.")
        return None

    expense_categories = [
        "🍔 Food",
        "🏠 Home",
        "💼 Work",
        "🏥 Health",
        "📚 Education",
        "🎉 Fun",
        "✨ Misc",
    ]

    while True:
        print("Select a category: ")

        for i, category_name in enumerate(expense_categories):
            print(f"  {i + 1}. {category_name}")

        value_range = f"[1 - {len(expense_categories)}]"

        try:
            selected_index = int(
                input(f"Enter a category number {value_range}: ")
            ) - 1

            if selected_index in range(len(expense_categories)):
                selected_category = expense_categories[selected_index]

                new_expense = Expense(
                    name=expense_name,
                    category=selected_category,
                    amount=expense_amount,
                )

                return new_expense

            else:
                print("❌ Invalid category. Please try again!")

        except ValueError:
            print("❌ Please enter a number.")
        
    
def save_expense_to_file(expense: Expense, expense_file_path):
    print(f"🎯 Saving User Expense: {expense} to {expense_file_path}")
    
    current_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(expense_file_path, "a", encoding="utf-8") as f:
        f.write(
            f"{expense.name},{expense.amount},{expense.category},{current_date}\n"
        )
        
def summarize_expenses(expense_file_path, budget):
    print(f"🎯 Summarizing User Expense")
    
    expenses: list[Expense] = []
    
    if not os.path.exists(expense_file_path):
        print("No expenses recorded yet.")
        return
        
    with open(expense_file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    for line in lines:
        parts = line.strip().split(",")

        if len(parts) >= 4:
            expense_name = parts[0]
            expense_amount = float(parts[1])
            expense_category = parts[2]
            expense_date = parts[3]

            line_expense = Expense(
                name=expense_name,
                amount=expense_amount,
                category=expense_category,
            )
            expenses.append(line_expense)
        
            print(f"📅 Added on: {expense_date}")

    amount_by_category = {}
    
    for expense in expenses:
        key = expense.category
        
        if key in amount_by_category:
            amount_by_category[key] += expense.amount
        else:
            amount_by_category[key] = expense.amount

    print("Expenses By Category 📈:")
    
    for key, amount in amount_by_category.items():
        print(f"  {key}: ${amount:.2f}")

    # Calculate total expenses
    total_spent = sum([x.amount for x in expenses])
    
    print(f"💵 Total Spent: ${total_spent:.2f}")
    
    print(f"🧾 Total Transactions: {len(expenses)}")
    
    latest_expense = expenses[-1]
    
    print(
        f"🕒 Most Recent Expense: {latest_expense.name} - ${latest_expense.amount:.2f}"
        )
    
    # Display remaining budget
    remaining_budget = budget - total_spent
    
    print(f"✅ Budget Remaining: ${remaining_budget:.2f}")
    
    if remaining_budget > 500:
        print("🎉 Great job! You're saving well this month.")
    
    if total_spent > budget:
        print("⚠️ Warning: You are over budget!")
        
    if len(expenses) == 0:
        print("No expenses to analyze.")
        return

    # Find highest expense
    highest_expense = max(expenses, key=lambda x: x.amount)

    print(f"🔥 Highest Expense: {highest_expense.name} - ${highest_expense.amount:.2f}")

    now = datetime.datetime.now()
    
    days_in_month = calendar.monthrange(now.year, now.month)[1]
    
    remaining_days = days_in_month - now.day

    if remaining_days > 0:
        daily_budget = remaining_budget / remaining_days
        print(green(f"👉 Budget Per Day: ${daily_budget:.2f}"))
    else:
        print("📅 Today is the last day of the month.")
    
    print("✅ Expense tracking completed successfully! ✅")


def green(text):
    return f"\033[92m{text}\033[0m"


if __name__ == "__main__":
    main()