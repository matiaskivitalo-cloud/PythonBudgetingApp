# Budgeting App

A desktop budgeting application built with Python, SQLite, and `customtkinter`. It allows you to track income and expenses, filter transactions by date range or category, and monitor your balance in real time through a modern dark-themed GUI (with a CLI option also available).

<img width="947" height="575" alt="image" src="https://github.com/user-attachments/assets/de744aaf-9e53-420e-aaec-e8f5e300115d" />
<img width="386" height="423" alt="image" src="https://github.com/user-attachments/assets/f78e2894-ee5c-464b-8150-0f99c7db3c18" />



## Features

* **Real-Time Balance Tracking:** Displays your current balance on the main dashboard and updates automatically whenever transactions are added or deleted.
* **Add Transactions:** Modal form for logging transactions with amount, date (`YYYY-MM-DD`), description, and optional category.
  * **Quick Date Entry:** One-click "Current Date" button to fill in today's date.
  * **Input Validation:** Validates numeric amounts and `YYYY-MM-DD` date formatting with inline error messages.
* **View & Manage Transactions:** Scrollable, color-coded list (green for income, red for expenses) with individual delete buttons and confirmation dialogs.
* **Filtering & Period Summaries:**
  * Filter by date range (`From` / `To`), category, and transaction type (`All`, `Income`, `Expense`).
  * Live summary bar displaying total **Income**, **Expenses**, and **Net** total for the selected period/filters.
* **Local Persistence:** Automatically initializes and stores all transaction data in a local SQLite database.

## Project Structure

```text
budgeting-app/
├── gui.py          # Main CustomTkinter graphical user interface
├── main.py         # Command-line interface (CLI) version
├── database.py     # SQLite database initialization and CRUD operations
├── models.py       # Transaction data model
└── README.md       # Project documentation
```

## Requirements

* Python 3.10+
* `customtkinter`

## Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/your-username/budgeting-app.git](https://github.com/your-username/budgeting-app.git)
   cd budgeting-app
   ```

2. Install the required dependency:
   ```bash
   python -m pip install customtkinter
   ```

## Usage

Run the graphical user interface:
```bash
python gui.py
```

*(Optional)* Run the command-line interface:
```bash
python main.py
```

### Quick Guide
1. Click **Create Transaction** to add a new income (positive number, e.g., `1500`) or expense (negative number, e.g., `-25.50`).
2. Click **View Transactions** to browse all entries, filter by date range, category, or type, and view the summary totals at the bottom of the window.
3. Click **Delete** next to any transaction to remove it after confirming the prompt.

## License

This project is open source and available under the [MIT License](LICENSE).
