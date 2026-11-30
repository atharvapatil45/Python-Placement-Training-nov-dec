print("Hello World")

a = 5
b = 10

if a < b:
    print("true")
else:
    print("False")

Age = int(input("enter age: "))
criteria_age = 18

if Age >= criteria_age:
    print("Yes, eligible for voting: ")
else:
    print("Not eligible")

min_bal = 2000
balance = 8000
wid_amt = int(input("enter amount to widraw: "))

if wid_amt > balance:
    print("Insufficient balance")
elif (balance - wid_amt) < min_bal:
    print("Invalid amt, Cannot widraw")
else:
    print("Amount widrawal done")

v1 = int(input("Enter a number v1: "))
v2 = int(input("Enter a number v2: "))

add = v1 + v2
sub = v1 - v2
mul = v1 * v2
div = v1 / v2

print("Addition:", add)
print("Substraction:", sub)
print("Multipliaction:", mul)
print("Division:", div)

a = int(input("enter value a: "))
b = int(input("enter value b: "))

print(f"a = {a}")
print(f"b = {b}")
print(" 1.Addition\n 2.Subtraction\n 3.Multiplication\n 4.Division")

choice = int(input("\nSelect an option: "))

if choice == 1:
    print(f"Addition = {a+b}")
elif choice == 2:
    print(f"Subtraction = {a-b}")
elif choice == 3:
    print(f"Multiplication = {a*b}")
elif choice == 4:
    print(f"Division = {a/b}")
else:
    print("Invalid choice")


#atm

balance = 10000

isRunning = True

def deposite(balance):

    deposite = int(input("Enter a amount to deposite: "))
    balance = balance + deposite
    print(f"amount deposited to ac={balance}")
    
def widraw(balance):
        widraw = int(input("Enter a amount to widraw: "))
        balance = balance - widraw
        print(f"amount widrawal done= {balance}")

while isRunning:
    print(" 1.balance\n 2.deposite\n 3.widraw\n 4.exit")

    choice = int(input("\nSelect an option: "))

    if (choice == 1):
        print(f"Balance={balance}")

    elif (choice == 2):
        deposite(balance)

    elif (choice == 3):
        widraw(balance)

    elif choice == 4:
        print("Thank you for using our ATM!")
        isRunning = False

    else:
        print("Invalid choice pls try again")


