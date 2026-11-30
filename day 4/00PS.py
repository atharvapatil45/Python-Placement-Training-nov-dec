#Object oriented p -class functions
# class Person:
#     det = "Comp"

#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def getAge(self):
#         return self.age 

# p1 = Person("Jhon",10)
# p_name = p1.name
# print("Name: ",p_name)

# p_age = p1.getAge()
# print("Age: ",p_age)

# p_dept = p1.dept
# print("Dept = ",p_dept)

'''import math as m
class Circle:
    pi = 3.14

    def __init__(self,radius):
        self.radius = radius

    def getArea(self,):
        return(m.pi*self.radius*self.radius)

    def getPerimeter(self,):
        return(2*m.pi*self.radius)

c1 = Circle(5)
print(c1.getArea())
p1 =Circle(5)
print(p1.getPerimeter())

#for college
class Course_info:
    college_name = "Saraswati college of engineering"

    def __init__(self, c_name,dur):
        self.course_name = c_name
        self.duration = dur

    def showInfo(self):
        return f"My course is {self.course_name} of duration {self.duration} at {py.college_name}"



py = Course_info("Python web computing", "1 month")
ja = Course_info("Full stack java", "2  months")
we = Course_info("Web computing", "1 month")

print(py.showInfo())
print(ja.showInfo())
print(we.showInfo())'''

class Bank:
    def __init__(self, ac_no, bal):
        self.ac_no = ac_no
        self.bal = bal

    def deposit(self, amount):
        self.bal = bal + amount

    def get_balance(self):
        print("balance= ",self.bal)


ac_no = 1000
bal = 2000
amount = 3000

b1 = Bank(ac_no, bal)
b1.deposit(amount)
b1.get_balance()
        





