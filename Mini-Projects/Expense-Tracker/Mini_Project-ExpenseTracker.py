# Create a console based expense tracker program in python that allows user to record daily expenses
# & view summaries like total spending. Use only concepts learned till Chapter 6 (loops, conditionals,
# lists, dictionaries, & basic input/output).

expenseList=[]

print("Welcome to expense tracker!!!")

while True:
    print("******MENU******")
    print("1. Add an expense")
    print("2. View all expenses")
    print("3. Total spending done so far")
    print("4. Exit")

    choice=int(input("Enter the choice: "))

    if choice==1:
        date=input("Enter the date of an expense: ")
        category=input("Enter the category of an expense: ")
        description=input("Enter more details about expense: ")
        amount=float(input("Enter the amount: "))

        expenses={
            "date":date,
            "category":category,
            "description":description,
            "amount":amount
        }

        expenseList.append(expenses)
        print("All expenses has been added successfully!!")

    elif choice==2:
        if(len(expenseList)==0):
            print("No expenses has been added...")
        else:
            print("These are all your expenses, have a look")
            count=1
            for eachexpense in expenseList:
                print(f"ExpenseNumber {count}--> {eachexpense["date"]}, {eachexpense["category"]},{eachexpense["description"]},{eachexpense["amount"]}")
                count=count+1

    elif choice==3:
        total=0
        for eachexpense in expenseList:
            total=total+eachexpense["amount"]
        print("/n Total expenses: ", total)


    elif choice==4:
        print("Thanks for using expense tracker!!!")
        break

    else:
        print("Please enter a valid option")
