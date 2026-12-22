#To implement the ATM machine.
#Accounts with pin numbers and their respective balances:
Accounts= {
    123:200000,
    345:50000,
    567:250000,
    789:125000,
    190:225000
}

#Total cash in ATM:

Total_Cash=5000000

#Pin verification:

Attempts=0

while Attempts<3:
    pin=int(input("Enter your pin number:"))
    if pin in Accounts:
        print("Pin verified successfully")
        Account_Balance=Accounts[pin]

        while True:
            print("******ATM Option******")
            print("1. Withdraw Money")
            print("2. Check Account Balance")
            print("3. Exit")
    

            choice=int(input("Enter the choice: "))

            if choice==1:
                Amount=int(input("Enter amount to be withdraw:"))
                if Amount>Total_Cash:
                    print("ATM has insufficient funds")
                elif Amount>Account_Balance:
                    print("Insufficient fund in your account")
                elif Amount%100 !=0:
                    print("Enter amount in multiples of 100")

                else:
                    Account_Balance=Account_Balance-Amount
                    Total_Cash=Total_Cash-Amount
                    Accounts[pin]=Account_Balance
                    print("Please collect your cash")
                    print("Available Balance in your account:", Account_Balance)

            elif choice==2:
                print("Available Balance in your account:", Account_Balance)

            elif choice==3:
                print("Thanks for using ATM machine!!!")
                break
            else:
                print("Please enter a valid option")

        break
    else:
        Attempts=Attempts+1
        print("Incorrect Pin number")
        

        if Attempts==3:
            print("Your account has been blocked due to 3 incorrect pin attempts. Please contact your branch manager")
