#decorators
"""
def deco_example(func):
    def wrapper ():
        print("Before")
        func()
        print("AFter")

    return wrapper

@deco_example
def greet():
    print("Hello world")"""

'''''
def changecase(func):
    def myinner():
        return func().upper()
    return myinner

@changecase
def myfunction():
    return "Hello world"

@changecase
def otherfunc():
    return "Bye Bye"

print(myfunction())
print(otherfunc())'''

#rock paper & scisor
import random

print("Rock---------Paper---------Scisor") 
print("wanna play?")


print("Choose an option:\n1.rock\n2.paper\n3.scisor")

try:
    choice = int(input("select an option: "))
    print("user choice:",choice)

    if (choice == 1):
        print(f"Your choice : Rock")
    elif (choice == 2):
        print(f"Your choice : Paper")
    elif (choice == 3):
        print(f"Your choice : Scissor")
    else:
        print("Invalid Choice")
        


    comp_ch = random.randint(1,3)
    print("computer choice: ",comp_ch)


    if (choice==3) and (comp_ch==1):
       print("computor win")

    elif (choice==2) and (comp_ch==3):
        print("computor win")
    elif (choice==1) and (comp_ch==2):
        print("computer win")
    elif (choice==1) and (comp_ch==1):
        print("It is tie")
    elif (choice==2) and (comp_ch==2):
        print("It is tie")
    elif (choice==3) and (comp_ch==3):
        print("It is tie")

except ValueError:
    print("Enter number between 1 to 3")

else:
        print("you win")


                                                                                                                                          