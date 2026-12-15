"""File containing the models for the application."""

class Transaction:
    """Class representing a financial transaction."""

    def __init__(self, amount, date, description, id=None, category=None):
        self.id = id
        self.amount = amount
        self.type = "Income" if amount >= 0 else "Expense"
        self.date = date
        self.description = description
        self.category = category  # Optional category for the transaction


    def __str__(self):
        category_str = f" {self.category}" if self.category else ""
        return (
            f"Transaction ID = {self.id}\n"
            f"{self.amount:.2f} {self.date} { self.type} {category_str}\n"
            f"{self.description}\n"
        )