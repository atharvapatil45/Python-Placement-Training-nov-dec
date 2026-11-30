# 1. create a student dictionary to store a student's details:
# 		Name: Rahul
# 		Age: 20
# 		Branch: Computer Engineering

student = {
        "Name": "Rahul",
		"Age" : 20,
 		"Branch": "Computer Engineering"

}
# 	i) Display the complete dictionary.
print(student)

# 	ii) Write a program to display the student's age using the key Age.		
age = (student["Age"])
print("Student age :",age)

	
# 2. Create a dictionary named products with the following data:
# 		'Laptop': 50000,
# 		'Mouse': 500,
# 		'Keyboard': 1000



products = {
    'Laptop': 50000,
 	'Mouse': 500,
 	'Keyboard': 1000
}
# 		i) display the price of Mouse.
mouse_price = products.get("Mouse")
print(mouse_price)

# 		ii) update price of keyboard to 1200
updated_price = products["keyboard"]=1200
print(updated_price)

# 3.Write a function calculate_grade() that accepts marks and returns:


# 	A for marks >= 90
# 	B for marks >= 75
# 	C for marks >= 50
# 	F for marks < 50

def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "F"


marks = int(input("Enter your marks: "))
grade = calculate_grade(marks)

print("Your grade is:", grade)
	
# 4. Write a function reverse_number() that accepts an integer and returns the reversed number.
		
num=123321
rev_num=0
temp=num
while num>0:
    digit=num%10
    rev_num=rev_num*10+digit
    num= num//10
    print("temp=",temp)
  
    if rev_num== temp:
        print("No is palindrome")
    else:
        print("No is not palindrome")