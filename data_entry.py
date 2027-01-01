from datetime import datetime

date_format="%d-%m-%y"
CATEGORIES={"I":"Income","E":"Expense"}

def get_date(prompt,allow_default=False):
    date_str=input(prompt)
    if(allow_default and not date_str):
        return datetime.today().strftime(date_format)
    else:
        try:
            valid_date=datetime.strptime(date_str,date_format)
            return valid_date.strftime(date_format)
        except ValueError:
            print("enter valid date in dd-mm-yy format")
            return get_date(prompt,allow_default)                     #recursive baar baar mangega date 

def get_amount():
    try:
        amount=float(input("enter amount: "))
        if(amount<0):
            raise ValueError("amount must be non-negative")
        return amount;
    except ValueError as e:
        print(e)
        return get_amount()


def get_category():
    category=input("Enter the category 'I' for Income 'E' for Expense").upper()

    if category in CATEGORIES:
        return CATEGORIES[category]
    
    print("Invalid Input Please Enter the category 'I' for Income 'E' for Expense")
    return get_category()

def get_description(): 
    return input("Enter a description(optional): ")
    


