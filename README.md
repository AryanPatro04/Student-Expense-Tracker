# Student Expense Tracker

Student Expense Tracker is a simple college project for keeping track of daily expenses.

Students usually spend money in many small places like canteen, travel, books, rent, recharge and stationery. After a few days, it becomes hard to remember how much was spent and where it went. This app keeps those records in one place and shows a basic dashboard summary.

## What This Project Does

An expense can be added by entering the amount, category, date and a short note. Every entry is saved in a CSV file, so the records are still available when the app is opened again.

The dashboard reads the saved data and shows useful details like total amount spent, current month spending, budget left and the category where most money was spent. It also shows charts for category-wise spending and monthly spending trend, which makes the expense data easier to understand.

The interface uses a dark dashboard style so the project looks clean without making the app too complicated.

## Tech Stack

- Python
- Streamlit
- Pandas
- CSV

## Tools Used

- GitHub

## Features

- Add daily expenses
- Save records in `expenses.csv`
- View all expenses in a table
- Check total spending
- Check current month spending
- Track monthly budget left
- Filter expenses by category and month
- View category-wise spending chart
- View monthly spending trend

## Pandas Usage

Pandas is used for the main data handling work in the project:

```python
pd.read_csv()
df.to_csv()
df["Amount"].sum()
df.groupby("Category")["Amount"].sum()
```

These operations help with reading the CSV file, saving new entries, calculating totals and preparing data for charts.

The project is kept in a single folder so the files are easy to upload and manage.

## Folder Structure

```text
Student_Expense_Tracker/
|
|-- app.py
|-- run_app.bat
|-- requirements.txt
|-- README.md
|-- .gitignore
`-- expenses.csv
```

## How to Run

Open the project folder in terminal and install the required libraries:

```bash
pip install -r requirements.txt
```

Start the Streamlit app:

```bash
streamlit run app.py
```

On Windows, `run_app.bat` can also be used after installing the requirements.
