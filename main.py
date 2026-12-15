"""This is the main module for the budgeting app. It provides a command-line interface for users to manage their transactions and view their balance."""

from datetime import datetime

import database

from models import Transaction

def main():
    """Main function to run the budgeting app."""
    database.initialize_database()
    
    while True:

        print("\nBudgeting App Menu:")
        print("1. Add Transaction")
        print("2. View Transactions")
        print("3. View Balance")
        print("4. Delete Transaction")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5):").strip()
        print(f"\nYou selected option {choice}.\n")

        if choice == "1":
            try:
                print("For spending, enter a negative amount. For income, enter a positive amount.")
                amount = float(input("Enter the amount: "))
            except ValueError:
                print("Invalid input. Please enter a valid amount.")
                continue
            try:
                date_input = input("Enter the date (YYYY-MM-DD) or leave blank for today: ").strip()
                if date_input:
                    date = str(datetime.strptime(date_input, "%Y-%m-%d").date())
                else:
                    date = str(datetime.now().date())
            except ValueError:
                print("Invalid date format. Please use YYYY-MM-DD.")
                continue
            description = input("Enter a description: ").strip()
            category = input("Enter a category (optional): ").strip()

            transaction = Transaction(amount=amount, date=date, description=description, category=category)
            database.add_transaction(transaction)
            print("Transaction added successfully!")

        elif choice == "2":
            transactions = database.get_all_transactions()
            if not transactions:
                print("No transactions found.")
            else:
                print("Transactions:")
                for transaction_id, transaction in transactions.items():
                    print(transaction)

        elif choice == "3":
            balance = database.get_balance()
            print(f"Current Balance: {balance:.2f}€")

        elif choice == "4":
            transactions = database.get_all_transactions()
            try:
                transaction_id = int(input("Enter the ID of the transaction to delete: "))
                if transaction_id in transactions:
                    print(f"{transactions[transaction_id]}")
                    confirm = input("Are you sure you want to delete this transaction? (y/n): ")
                    if confirm.lower() == "y":
                        database.delete_transaction(transaction_id)
                        print("Transaction deleted successfully!")
                    else:
                        print("Transaction deletion cancelled.")
                else:
                    print("Transaction not found.")
            except ValueError:
                print("Invalid input. Please enter a valid transaction ID.")

        elif choice == "5":
            print("Exiting the app. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()