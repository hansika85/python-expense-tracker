\# Python CLI Expense Tracker



A lightweight, command-line personal finance tool built in Python to log daily expenses, track category-wise spending, and persist records locally using JSON.



\## Features

\- \*\*Expense Logging:\*\* Record expenses with amount, category, notes, and automatic timestamps.

\- \*\*Input Validation:\*\* Handles invalid or negative entries gracefully without crashing.

\- \*\*Formatted History:\*\* Displays all logged transactions in a clean, aligned terminal table.

\- \*\*Spending Analytics:\*\* Calculates total expenditure and breaks down spending by category.

\- \*\*Persistent Storage:\*\* Automatically reads from and writes to a local `expenses.json` file.



\## Tech Stack

\- \*\*Language:\*\* Python 3 (Standard Library: `json`, `os`, `datetime`)



\## How to Run Locally

1\. \*\*Clone the repository:\*\*

&#x20;  ```bash

&#x20;  git clone https://github.com

&#x20;  cd python-expense-tracker

&#x20;  ```

2\. \*\*Run the script:\*\*

&#x20;  ```bash

&#x20;  python expense\_tracker.py

&#x20;  ```



\## Sample Output

```text

=== Expense Tracker ===

1\. Add Expense

2\. View All Expenses

3\. View Spending Summary

4\. Exit

Choose an option: 2



\--- All Expenses ---

Date               | Category     | Amount     | Note

\------------------------------------------------------------

2026-12-30 14:15   | Food         | ₹120.00    | Lunch at canteen

2026-12-30 14:40   | Travel       | ₹45.00     | Metro ticket



=== Expense Tracker ===

1\. Add Expense

2\. View All Expenses

3\. View Spending Summary

4\. Exit

Choose an option: 3



\--- Spending Summary ---

Total Spent: ₹165.00



By Category:

&#x20; - Food: ₹120.00

&#x20; - Travel: ₹45.00

```



\## Future Improvements

\- Export expense history to CSV/Excel format

\- Add monthly budget limits with overspending alerts



