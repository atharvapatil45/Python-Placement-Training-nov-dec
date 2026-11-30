#atm

balance = 0
choice = 0

def deposit():
    global balance
    depo = int(input("Enter the amount to be deposited: "))
    if depo <= 0:
        print("Invalid amount")
    else:
        balance += depo
        print(f"Rs{depo} is deposited")

def withdraw():
    global balance
    withdraw = int(input("Enter the amount to withdraw: "))
    if withdraw <= 0:
        print("Invalid amount")
    elif withdraw > balance:
        print("Insufficient balance")
    else:
        balance -= withdraw
        print(f"Rs{withdraw} is withdrawn")

def show_balance():
    print(f"Your balance is Rs{balance}")

while choice != 4:
    print("\n1.Deposit\n2.Withdraw\n3.Show balance\n4.Exit")

    try:
        choice = int(input("Select an option: "))

        if choice == 1:
            deposit()

        elif choice == 2:
            withdraw()

        elif choice == 3:
            show_balance()

        elif choice == 4:
            print("Thank you! Goodbye.")

        else:
            print("Invalid option, try again")
    except ValueError:
        print("enter no")