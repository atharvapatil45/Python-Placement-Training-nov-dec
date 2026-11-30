'''
try:
    num = int(input("Enter a number: "))
    result = 100/num

    print("Result:",result)

except ZeroDivisionError:
    print("Zero not allowed")

except ValueError:
    print("Enter valid numerical value")

except NameError:
    print("Variable not declared")
finally:
    print("In finally block")'''

#for loop
'''
for x in range(5):

    print(x)#it will prinnt 0 to 4

sum = 0
for x in range(10,21):
    sum = sum + x
    print("sum:",sum)
'''
for x in range(0,11,2):   #starting point, end before this no, gap
    even = (x )
  
    print("Even number: ",even)

for x in range(1,11,2):
    odd = (x)
    print("Odd numbers: ",odd)
