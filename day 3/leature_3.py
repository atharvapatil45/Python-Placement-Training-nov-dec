#multiplication 
'''for i in range(0,11):
    mul = i*5
    print(f"Table of 5:5x{i}=", mul)'''

#swapping to two numbers
'''a=5
b=10

temp = a
a = b 
b= temp
print("value of b:",b)'''

#find greater no 
'''a = 10
b = 40 
c = 20

if (a > b and a > c):
    print("greater number is", a)
elif (b > a and b> c):
    print("Greater number is",b)
else:
    print("greater no is c")'''


#  faranite to celcius

'''tempp = float(input("Temperature in faranite:"))

c = (tempp - 32)*(5/9)

print("temperature in degree celsious:",c)'''

#find vowels
'''text = "Meaning: REturns all records from the Department (right) table and matching records from the students"
vowels = "aeiou"
cnt = 0
vowel_list = []
for char in text.lower():
    
    if char in vowels:
        if char not in vowel_list:
            vowel_list.append(char)
      
        cnt = cnt + 1

print("List of vowels = ",vowel_list)
print("count =",cnt)'''

# foe numbers
'''num_list = [34,45,90,34,55,80,12,40,80]
listt=[]

for num in num_list:
    if num%5 == 0:

       
        listt.append(num)
        print("Number divisible by 5:",listt)

unique_list = list(set(num_list))
print(unique_list)'''

#leap year
'''a = int(input("Enter year: "))

if a %4 == 0 :
    print("It is a leap year")

elif a  %100 ==0 and a %400 ==0 :
    print("it is leap  year")

else:
    print("not leap year")'''

#pattern making
'''for row in range(1,6):
    for num in range  (row):

        print(num+1, end=" ")
    print("\n")'''

#reverse the number
'''num = 27112026
rev_num = 0

while num > 0:
    digit = num%10
    rev_num = rev_num*10 + digit
    num = num //10

print("rev no = ", rev_num)'''


#Palindrome
'''num=123321
rev_num=0
temp=num
while num>0:
    digit=num%10
    rev_num=rev_num*10+digit
    num= num//10
    print("temp=",temp)
    print()
    if rev_num== temp:
        print("No is palindrome")
    else:
        print("No is not palindrome")'''

#sum of first 10 number
'''num = int(input("enter a range: "))
sum = 0

for i in range(1,num):
    
    sum = sum + i
    print(sum)'''

#LARGEST NO 
'''list=[10,20,30,40]
largest=list[0]
for num in list:
    if num > largest:
        largest=num

print(largest)'''

#smallest

'''lst = [10,20,30,40,50]
smallest = lst[3]
for num in lst:
    if  smallest> num:
        smallest = num
        print(smallest)'''

#sort even odd
'''list = [ 1,2,4,3,5,6,7,8,9,10]
even_count = 0
odd_count = 0
for num in list:
    if num%2 == 0:
        even_count += 1
        print("total even no =",even_count)

    else:
        
        odd_count += 1
        print("total odd no =", odd_count)'''

#addition using fn

'''def addition(num1 ,num2):
    sum = num1 + num2
    print("sum",sum)

num1 = 11
num2 = 22

addition(num1,num2)

def substraction(num1 ,num2):
    sub = num2 - num1
    print("sum",sub)

substraction(num1,num2)

tempr = float(input("Enter a teamperature:"))
def fara_to_cel(tempr):
    celcius= (tempr - 32)*(5/9)
    
    print("Tempperature in cel: ",celcius)

fara_to_cel(tempr)'''

# calculate area
'''import math
R = float(input("enter a radius:"))

def area_circle(R, pi=3.14):
    area = pi*R*R
    print("Area of a circle=",area)

area_circle(R)'''

#cal simple intrest

'''try:
    PA = float(input("Enter value of PA: "))
    Time = float(input("Enter no of years: "))
    

    def simple_intrest(SI,ROI = 0.7):
        SI = (PA*ROI*Time)/100
        print("Simple intrest on money = ",SI)

    simple_intrest(PA,Time)
except ValueError:
    print("Enter valid input")'''

#Dictionary of country and capitals
dict = {
    "india":"delhi",
    "japan":"tokyo",
    "france":"paris",
    "australlia": "canberra",
    "nepal":"katmandu"
}

def getCapital(countries, country):
    capital = countries.get(country)
    print("Capital=", capital)

getCapital(dict, "india")


'''for keys in dict.keys():
    print(keys)
for values in  dict.values():
    print(values)'''


student = {
     "nita":78,
     "ram":54,
     "sonu":99,
     "snax":93
}

for keys in student.keys():
    print(keys)
for values in  student.values():
    print(values)

def getmarks(student, marks):
    marks = student.get(marks)
    print("marks=", marks)

getmarks(student, "sonu" )