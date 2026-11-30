#atm using defination fn
balance = 10000

isRunning = True

while isRunning:
    print(" 1.balance\n 2.deposite\n 3.widraw\n 4.exit")

    choice = int(input("\nSelect an option: "))

    if (choice == 1):
        print(f"Balance={balance}")

    elif (choice == 2):
        deposite = int(input("enter a amount: "))
        balance = balance + deposite
        print(f"amount deposited to ac={balance}")

    elif (choice == 3):
        widraw = int(input("enter a amount: "))
        balance = balance - widraw
        print(f"amount widrawal done= {balance}")

    elif choice == 4:
        print("Thank you for using our ATM!")
        isRunning = False

    else:
        print("Invalid choice pls try again")


#Calculator
a = int(input("enter value a: "))
b = int(input("enter value b: "))

print(f"a = {a}")
print(f"b = {b}")
print(" 1.Addition\n 2.Subtraction\n 3.Multiplication\n 4.Division")
choice = int(input("\nSelect an option: "))
if (choice == 1):
    print(f"Addition = {a+b}")
elif (choice == 2):
    print(f"Subtraction = {a-b}")
elif (choice == 3):
    print(f"Multiplication = {a*b}")
else:
    print(f"Division = {a/b}")