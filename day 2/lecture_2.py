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
        print("Enter number between 1 to 4")


try:
    num = int(input("Enter a number: "))
    result = 100/num
    print("Result:", result)

except ZeroDivisionError:
    print("Zero not allowed")

except ValueError:
    print("Enter valid numerical value")

except NameError:
    print("Variable not declared")

finally:
    print("In finally block")


for x in range(5):
    print(x)


sum = 0
for x in range(10, 21):
    sum = sum + x
    print("sum:", sum)


for x in range(0, 11, 2):
    even = x
    print("Even number: ", even)


for x in range(1, 11, 2):
    odd = x
    print("Odd numbers: ", odd)


student_list = ["yash", "raj", "sam"]
print("student_list:", student_list[2])

student_list[2] = "john"
print(student_list[2])

for student in student_list:
    print(student)


employee = ["raj", "sidd", "john", "mina", "pari", 3, 4, 5, 6, 11]

employee.append("snax")
employee.remove("mina")
employee.reverse()
employee.insert(3, "mina")
employee.pop(8)
print("Employee list:", employee)


student = {
    "name": "RAJ",
    "roll": 54,
    "std": 9,
    "marks": 93
}

name = student.get("name")
print(name)

student["clg"] = "Saraswati"

keys = student.keys()
print(keys)

items = student.items()
print(items)

update = student.update({"name": 'ram'})
print(update)

student["marks"] = 100
print(student)

for student_key in student.keys():
    print(student_key)

for student_val in student.values():
    print(student_val)


employee = {
    "emp_id": 110,
    "name": "john",
    "dept": "IT",
    "salary": 55000,
    "experiance": 10
}

employee["joining"] = 2025

dept_name = employee["dept"]
print(dept_name)

for employee_keys in employee.keys():
    print(employee_keys)

for employee_val in employee.values():
    print(employee_val)

dept_name = employee.get("dept")
print(dept_name)
#decorators

def deco_example(func):
    def wrapper ():
        print("Before")
        func()
        print("AFter")

    return wrapper

@deco_example
def greet():
    print("Hello world")

greet()
