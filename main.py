import pandas as pd
import csv
from datetime import datetime

from data_entry import get_category,get_amount,get_date,get_description

class CSV:
    csv_file="finance_data.csv"
    COLUMNS=["date","amount","category","description"]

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


def add():
    CSV.initialize_file()
    date=get_date("Enter the Transaction date in dd-mm-yy format or press enter for today's date",allow_default=True)
    amount=get_amount()
    category=get_category()
    description=get_description()

    CSV.add_entry(date,amount,category,description)


add()