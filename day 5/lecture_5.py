#Inheritance

import math 

class Shape(): #parent class
    def calc_area():
        pass
    def calc_peri():
        pass

class Circle(Shape): #child class

    def __init__(self,r):
        self.r = r

    def calc_area(self):
        return math.pi * r * r

    def calc_peri(self):
        return 2*math.pi*r

r = int(input("Enter a radius:"))
c1 = Circle(r)
c_area = round(c1.calc_area(),2)
c_peri = c1.calc_peri()

print("Area of a circle = ",c_area)
print("Perimeter of a circle = ",c_peri)


# Animal - parent
# Dog - getName()
#         getNoOfLegs()

#single inheritance

class Animal():

    def getName(self):
        pass
    def getNoOfLegs(self):
        pass

class Dog(Animal):

    def __init__(self,name,legs):
        self.name = name 
        self.legs = legs 

    def getName(self,name):
        return name

    def getNoOfLegs(self,legs):
        return legs

name = str(input("enter a name: "))
legs = 4

n = Dog(name,legs)
d_name = n.getName(name)
d_legs = n.getNoOfLegs(legs)

print("Name of dog is: ",d_name)
print("Number of legs: ",d_legs)

