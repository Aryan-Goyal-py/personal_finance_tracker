# Personal Finance Tracker

A Python-based Personal Finance Tracker that allows users to record income and expenses, analyse transactions over a selected date range, and visualize financial activity.

## Features

- **Add Transactions:** Record income and expenses with date, amount, category and description.
- **Input Validation:** Validates dates, amounts and transaction categories.
- **CSV Storage:** Stores transaction records in a CSV file.
- **Date Filtering:** View transactions within a specified date range.
- **Financial Summary:** Calculates total income, total expenses and net savings.
- **Data Visualization:** Visualizes income and expenses over time using Matplotlib.

## Technologies Used

- Python
- Pandas
- Matplotlib
- CSV Module
- Datetime Module

## Project Structure

```text
personal_finance_tracker/
│
├── main.py
├── data_entry.py
├── finance_data.csv
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Aryan-Goyal-py/personal_finance_tracker.git
```

2. Navigate to the project directory:

```bash
cd personal_finance_tracker
```

3. Install the required libraries:

```bash
pip install pandas matplotlib
```

## Run the Project

```bash
python main.py
```

## How It Works

1. Select the option to add a transaction.
2. Enter the transaction date, amount, category and description.
3. Select the date-range option to view transactions and financial summaries.
4. Choose whether to display a graph of income and expenses over time.
5. Exit the application.

## Data Storage

All transactions are stored in `finance_data.csv`, which is automatically initialized if it does not exist.

## Author

**Aryan Goyal**

GitHub: [Aryan-Goyal-py](https://github.com/Aryan-Goyal-py)
