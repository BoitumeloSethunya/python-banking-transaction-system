# initializing to 0
initial_balance = 0
balance = 0
choice = '' 
show = True

while choice != '4' and show == True:
    print("1. Deposit money")
    print("2. Withdraw money")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice: ")
    balance = balance

    if choice == '1':
        amount = int(input("Enter the amount you want to deposit: "))
        if amount > 0:
            balance = initial_balance + amount
            print(
                f"You have successfully deposited {balance} in your account"
            )
            print(f"Your balance is {balance}")
        else:
            print("We cant accept negative deposits")
            print(f"Your balance is {balance}")
    elif choice == '2':
        amount = int(input("Enter the amount you want to withdraw: "))
        if balance >= amount:
            balance = balance - amount
            print(f"You have successfully withdrawn {amount} from your account")
            print(f"Your balance is {balance}")
        else:
            print("You have insufficient funds.")
            print(f"Your balance is {balance}") 
    elif choice == '3':
        print(f"Your balance is {balance}")
    elif choice == '4':
        show = False
    else:
        print("invalid choice, Try again.")
        
print("TRANSACTIONS SUCCEDED!!!")