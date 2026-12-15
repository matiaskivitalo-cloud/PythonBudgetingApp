"GUI for the budgeting app using customtkinter. This module provides a graphical user interface for the budgeting application, allowing users to interact with the app through buttons, labels, and other GUI elements."

import customtkinter as ctk

import database

from tkinter import messagebox

from models import Transaction

from datetime import datetime

database.initialize_database()

def update_balance_label():
    """Update the balance label with the current balance."""
    balance = database.get_balance()
    balance_label.configure(text=f"The current balance is: {balance:.2f}€")

def save_transaction(amount_entry, date_entry, description_entry, category_entry, error_label, window):
    """Save a new transaction to the database."""
    try:
        amount = float(amount_entry.get())
    except ValueError:
        error_label.configure(text="Invalid amount. Please enter a number.")
        return

    date = date_entry.get().strip()
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        error_label.configure(text="Invalid date. Use YYYY-MM-DD format.")
        return

    description = description_entry.get().strip()
    category = category_entry.get().strip()

    transaction = Transaction(amount=amount, date=date, description=description, category=category)
    database.add_transaction(transaction)

    update_balance_label()
    window.destroy()

def open_create_transaction_window():
    """Open a new window to create a transaction."""
    create_transaction_window = ctk.CTkToplevel(app)
    create_transaction_window.title("Create Transaction")
    create_transaction_window.geometry("500x520")

    create_transaction_window.transient(app)  # Make the create transaction window modal
    create_transaction_window.grab_set()  # Prevent interaction with the main window while the create transaction window is open
    create_transaction_window.focus_set()  # Set focus to the create transaction window

    amount_label = ctk.CTkLabel(create_transaction_window, text="Amount:")
    amount_label.pack(pady=5)
    amount_entry = ctk.CTkEntry(create_transaction_window)
    amount_entry.pack(pady=5)

    date_label = ctk.CTkLabel(create_transaction_window, text="Date (YYYY-MM-DD):")
    date_label.pack(pady=5)
    date_entry = ctk.CTkEntry(create_transaction_window)
    date_entry.pack(pady=5)

    def set_current_date():
        date_entry.delete(0, "end")
        date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

    today_button = ctk.CTkButton(create_transaction_window, text="Current Date", width=110, height=24, command=set_current_date)
    today_button.pack(pady=(0, 5))

    description_label = ctk.CTkLabel(create_transaction_window, text="Description:")
    description_label.pack(pady=5)
    description_entry = ctk.CTkEntry(create_transaction_window)
    description_entry.pack(pady=5)

    category_label = ctk.CTkLabel(create_transaction_window, text="Category (optional):")
    category_label.pack(pady=5)
    category_entry = ctk.CTkEntry(create_transaction_window)
    category_entry.pack(pady=5)

    error_label = ctk.CTkLabel(create_transaction_window, text="", text_color="red")
    error_label.pack(pady=5)

    save_button = ctk.CTkButton(
        create_transaction_window,
        text="Save Transaction",
        command=lambda: save_transaction(
            amount_entry, date_entry, description_entry, category_entry, error_label, create_transaction_window
        )
    )
    save_button.pack(pady=10)

def delete_transaction(transaction_id, row_frame, on_delete=None):
    """Delete a transaction from the database and remove its row from the GUI."""
    if not messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this transaction?"):
        return

    database.delete_transaction(transaction_id)
    row_frame.destroy()
    update_balance_label()
    if on_delete:
        on_delete()


def view_transactions():
    """Open a new window to view, filter, and summarize transactions."""
    transactions_window = ctk.CTkToplevel(app)
    transactions_window.title("View Transactions")
    transactions_window.geometry("680x720")

    transactions_window.transient(app)
    transactions_window.grab_set()
    transactions_window.focus()

    # 1. Suodatuspalkki (ajanjakso + kategoria)
    filter_frame = ctk.CTkFrame(transactions_window)
    filter_frame.pack(fill="x", padx=10, pady=(10, 5))

    start_date_entry = ctk.CTkEntry(filter_frame, placeholder_text="From (YYYY-MM-DD)", width=140)
    start_date_entry.pack(side="left", padx=5, pady=8)

    end_date_entry = ctk.CTkEntry(filter_frame, placeholder_text="To (YYYY-MM-DD)", width=140)
    end_date_entry.pack(side="left", padx=5, pady=8)

    category_filter_entry = ctk.CTkEntry(filter_frame, placeholder_text="Category")
    category_filter_entry.pack(side="left", padx=5, pady=8, expand=True, fill="x")

    # 2. Income / Expense -erottelu
    type_var = ctk.StringVar(value="All")
    type_selector = ctk.CTkSegmentedButton(
        transactions_window,
        values=["All", "Income", "Expense"],
        variable=type_var,
        command=lambda _: refresh_list()
    )
    type_selector.pack(fill="x", padx=10, pady=5)

    # 3. Vieritettävä tapahtumalista
    scroll_frame = ctk.CTkScrollableFrame(transactions_window)
    scroll_frame.pack(fill="both", expand=True, padx=10, pady=5)

    # 4. Yhteenvetopalkki alareunaan (ajanjakson summat)
    summary_frame = ctk.CTkFrame(transactions_window)
    summary_frame.pack(fill="x", padx=10, pady=(5, 10))

    income_sum_label = ctk.CTkLabel(summary_frame, text="Income: +0.00€", text_color="#4CAF50", font=("Arial", 13, "bold"))
    income_sum_label.pack(side="left", padx=15, pady=10, expand=True)

    expense_sum_label = ctk.CTkLabel(summary_frame, text="Expenses: -0.00€", text_color="#F44336", font=("Arial", 13, "bold"))
    expense_sum_label.pack(side="left", padx=15, pady=10, expand=True)

    net_sum_label = ctk.CTkLabel(summary_frame, text="Net: 0.00€", font=("Arial", 13, "bold"))
    net_sum_label.pack(side="left", padx=15, pady=10, expand=True)

    def refresh_list():
        for widget in scroll_frame.winfo_children():
            widget.destroy()

        start_date = start_date_entry.get().strip()
        end_date = end_date_entry.get().strip()
        category_query = category_filter_entry.get().strip().lower()
        selected_type = type_var.get()

        transactions = database.get_all_transactions()
        total_income = 0.0
        total_expense = 0.0
        found_any = False

        for transaction_id, transaction in transactions.items():
            # Ajanjakson tarkistus
            if start_date and transaction.date < start_date:
                continue
            if end_date and transaction.date > end_date:
                continue

            # Kategorian tarkistus
            tx_category = (transaction.category or "").lower()
            if category_query and category_query not in tx_category:
                continue

            # Income / Expense -suodatus
            is_income = transaction.amount >= 0
            if selected_type == "Income" and not is_income:
                continue
            if selected_type == "Expense" and is_income:
                continue

            # Laske ajanjakson summat
            if is_income:
                total_income += transaction.amount
            else:
                total_expense += transaction.amount

            found_any = True
            row_frame = ctk.CTkFrame(scroll_frame)
            row_frame.pack(fill="x", pady=5)

            amount_color = "#4CAF50" if is_income else "#F44336"
            transaction_label = ctk.CTkLabel(
                row_frame,
                text=str(transaction),
                justify="left",
                anchor="w",
                text_color=amount_color
            )
            transaction_label.pack(side="left", padx=10, pady=5)

            delete_button = ctk.CTkButton(
                row_frame,
                text="Delete",
                width=70,
                command=lambda tid=transaction_id, rf=row_frame: delete_transaction(tid, rf, on_delete=refresh_list)
            )
            delete_button.pack(side="right", padx=5)

        if not found_any:
            no_match_label = ctk.CTkLabel(scroll_frame, text="No matching transactions found.")
            no_match_label.pack(pady=20)

        # Päivitä alareunan yhteenveto
        net_total = total_income + total_expense
        income_sum_label.configure(text=f"Income: +{total_income:.2f}€")
        expense_sum_label.configure(text=f"Expenses: {total_expense:.2f}€")
        net_sum_label.configure(text=f"Net: {net_total:.2f}€")

    def clear_filters():
        start_date_entry.delete(0, "end")
        end_date_entry.delete(0, "end")
        category_filter_entry.delete(0, "end")
        type_var.set("All")
        refresh_list()

    filter_button = ctk.CTkButton(filter_frame, text="Filter", width=65, command=refresh_list)
    filter_button.pack(side="left", padx=5, pady=8)

    clear_button = ctk.CTkButton(filter_frame, text="Clear", width=60, fg_color="gray", command=clear_filters)
    clear_button.pack(side="left", padx=5, pady=8)

    refresh_list()

app = ctk.CTk()  # Create the main application window
app.title("Budgeting App")  # Set the title of the window
app.geometry("800x600")  # Set the size of the window

balance_label = ctk.CTkLabel(app, text=f"The current balance is: {database.get_balance():.2f}€")  # Label to display the current balance
balance_label.pack(pady=20)  # Add the balance label to the window with padding

create_transaction_button = ctk.CTkButton(app, text="Create Transaction", command=open_create_transaction_window)  # Button to create a new transaction
create_transaction_button.pack(pady=10)  # Add the create transaction button to the window

view_transactions_button = ctk.CTkButton(app, text="View Transactions", command=view_transactions)  # Button to view all transactions
view_transactions_button.pack(pady=10)  # Add the view transactions button to the window


app.mainloop()  # Start the main event loop of the application