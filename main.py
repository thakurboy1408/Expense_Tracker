from tracker import add_expense, view_expenses, total_expenses

def main():
    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total Spending")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            item = input("Enter item name: ").strip()
            if item == "":
                print("Item name cannot be empty.")
                continue
            try:
                amount = float(input("Enter amount: ").strip())
                if amount < 0:
                    print("Amount cannot be negative.")
                    continue
            except ValueError:
                print("Please enter a valid numeric amount.")
                continue
            category = input("Enter category: ").strip()
            if category == "":
                print("Category cannot be empty.")
                continue
            add_expense(item, amount, category)

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expenses()

        elif choice == "4":
            print("Exiting Expense Tracker. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 4.")
if __name__ == "__main__":
    main()
    
    