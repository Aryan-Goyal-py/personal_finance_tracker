import pandas as pd
import csv
from datetime import datetime
import matplotlib.pyplot as plt

from data_entry import get_category,get_amount,get_date,get_description

class CSV:
    csv_file="finance_data.csv"
    COLUMNS=["date","amount","category","description"]
    FORMAT="%d-%m-%y"

    @classmethod
    def initialize_file(cls):

        try:
            pd.read_csv(cls.csv_file)
        except FileNotFoundError:
            df= pd.DataFrame(columns=cls.COLUMNS)
            df.to_csv(cls.csv_file,index=False)

    @classmethod
    def add_entry(cls,date,amount,category,description):
        new_entry={
            "date":date,
            "amount":amount,
            "category":category,
            "description":description
        }
        with open(cls.csv_file,'a',newline="") as csvfile:
            writer=csv.DictWriter(csvfile,fieldnames=cls.COLUMNS)
            writer.writerow(new_entry)
        print("entry added successflly")

    @classmethod
    def get_transactions(cls,start_date,end_date):
        df=pd.read_csv(cls.csv_file)
        df["date"]=pd.to_datetime(df["date"],format=CSV.FORMAT)
        start_date=datetime.strptime(start_date,CSV.FORMAT)
        end_date=datetime.strptime(end_date,CSV.FORMAT)

        mask=(df["date"]>= start_date) & (df["date"]<=end_date)
        filtered_df=df.loc[mask]

        if filtered_df.empty:
            print("no transactions in this range")
        else:
            print(f"Transactions from {start_date.strftime(CSV.FORMAT)} to {end_date.strftime(CSV.FORMAT)}")

            print(filtered_df.to_string(index=False,formatters={"date": lambda x: x.strftime(CSV.FORMAT)}))

        total_income=filtered_df[filtered_df["category"]=='Income']["amount"].sum()
        total_expense=filtered_df[filtered_df["category"]=='Expense']["amount"].sum()

        print("\n summary")
        print(f"Total income: ${total_income:.2f}")
        print(f"Total expense: ${total_expense:.2f}")
        print(f"Net savings: ${(total_income-total_expense):.2f}")

        return filtered_df

    
def add():
    CSV.initialize_file()
    date=get_date("Enter the Transaction date in dd-mm-yy format or press enter for today's date",allow_default=True)
    amount=get_amount()
    category=get_category()
    description=get_description()

    CSV.add_entry(date,amount,category,description)


def plot_transactions(df):
    df=df.copy()
    df=df.set_index("date")

    income_df=(
        df[df["category"]=="Income"]["amount"]
        .resample("D")
        .sum()
        .reindex(df.index,fill_value=0)
    )

    expense_df=(
        df[df["category"]=="Expense"]["amount"]
        .resample("D")
        .sum()
        .reindex(df.index,fill_value=0)
    )

    plt.figure(figsize=(10,5))

    plt.plot(
        income_df.index,
        income_df,
        label="Income",
        color="g"
    )

    plt.plot(
        expense_df.index,
        expense_df,
        label="Expense",
        color="r"
    )

    plt.xlabel("Date")
    plt.ylabel("Amount")
    plt.title("Income and Expenses Over Time")
    plt.legend()
    plt.grid(True)
    plt.show()

    
def main():
    while True:
        print("\n1. Add a new transaction")
        print("2. View transactions and summary within a date range")
        print("3. Exit")

        choice=input("Enter your choice (1-3): ")

        if choice=="1":
            add()

        elif choice=="2":
            start_date=get_date("Enter the start date (dd-mm-yy): ")
            end_date=get_date("Enter the end date (dd-mm-yy): ")
            df=CSV.get_transactions(start_date,end_date)

            if input("do you wanna see a plot 'y' or 'n':").lower() =="y":
                plot_transactions(df)

        elif choice=="3":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Enter 1, 2 or 3.")


if __name__=="__main__":
    main()