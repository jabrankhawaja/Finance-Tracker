import datetime
#Step 1 – Get Monthly Salary
def get_monthly_salary():
    while True:
            try:
                salary=float(input("Enter your monthly salary? "))
                if salary <=0:
                    print("Salary must be greater than 0.")
                else:
                    return round(salary,2)
            except ValueError:
                print("Invalid input.Please enter a number.")
# Step 2 – Add Expense
def add_expense():
    while True:
        try:
            amount=float(input("Enter expense amount: "))
            if amount<=0:
                print("Amount should be positive. ")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")
    category=input("Enter cateogory (e.g. rent,food, transport):").strip().lower().title()
    date_input= input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    if date_input == "":
        date=datetime.date.today()
    else:
        try:
            date=datetime.datetime.strptime(date_input,"%Y-%m-%d").date()
        except ValueError:
            print("Invalid date format.Using todays date instead. ")
            date=datetime.date.today()
    expense={
        "amount":round(amount,2),
        "category":category,
        "date":date
    }
    return expense
#Step 3 – View Expenses
def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet. ")
        return
    print("\n---Expense List---")
    for i, exp in enumerate(expenses,start=1):
        print(f"{i}.{exp['date']} | {exp['category']} |${exp['amount']}")
    print()
# Step 4 – View Summary
def view_summary(salary,expenses):
    total_spent=sum(exp["amount"] for exp in expenses)
    remaining=round(salary-total_spent,2)
    print("\n--- Summary ---")
    print(f"Monthly Salary: ${salary}")
    print(f"Total Spent:    ${total_spent}")
    print(f"Remaining:      ${remaining}")
    print()
# Main Program
def main():
    salary=get_monthly_salary()
    expenses=[]
    while True:
        print("\n--- Personal Finance Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Summary")
        print("4. Exit")
        choice=input("choose an option (1-4): ").strip()
        if choice=="1":
            expense=add_expense()
            expenses.append(expense)
            print("Expenses added successfully.")
        elif choice=="2":
            view_expenses(expenses)
        elif choice == "3":
            view_summary(salary, expenses)
        elif choice == "4":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice.Please enter 1 to 4. ")
if __name__=="__main__":
    main()