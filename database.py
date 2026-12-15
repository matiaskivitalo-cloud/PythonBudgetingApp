"""SQLite database implementation for the budgeting application."""

import sqlite3

from models import Transaction

CREATE_TRANSACTIONS_TABLE = """CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL NOT NULL,
    type TEXT NOT NULL,
    date TEXT NOT NULL,
    description TEXT,
    category TEXT
)"""

DB_NAME = "budgeting_app.db"

def initialize_database():
    """Initialize the database and create necessary tables."""
    with sqlite3.connect(DB_NAME) as connection:
        cursor = connection.cursor()
        cursor.execute(CREATE_TRANSACTIONS_TABLE)

def add_transaction(transaction):
    """Add a transaction to the database."""
    with sqlite3.connect(DB_NAME) as connection:
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO transactions (amount, type, date, description, category) VALUES (?, ?, ?, ?, ?)",
            (transaction.amount, transaction.type, transaction.date, transaction.description, transaction.category)
        )
        transaction_id = cursor.lastrowid
        transaction.id = transaction_id  # Set the ID of the transaction object

def get_all_transactions():
    """Retrieve all transactions from the database."""

    with sqlite3.connect(DB_NAME) as connection:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM transactions")
        transactions = cursor.fetchall()

    transaction_objects_dict = {}
    for transaction in transactions:
        transaction_obj = Transaction(
            amount=transaction[1],
            date=transaction[3],
            description=transaction[4],
            id=transaction[0],
            category=transaction[5]
        )
        transaction_objects_dict[transaction[0]] = transaction_obj
    return transaction_objects_dict

def get_balance():
    """Calculate and return the current balance based on all transactions."""
    with sqlite3.connect(DB_NAME) as connection:
        cursor = connection.cursor()
        cursor.execute("SELECT SUM(amount) FROM transactions")
        balance = cursor.fetchone()[0]
    return balance if balance is not None else 0.0

def delete_transaction(transaction_id):
    """Delete a transaction from the database by its ID."""
    with sqlite3.connect(DB_NAME) as connection:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM transactions WHERE id = ?", (transaction_id,))
        deleted_rows = cursor.rowcount

    return deleted_rows > 0  # Return True if a row was deleted, False otherwise