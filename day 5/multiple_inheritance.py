#parent class 1
class Person:
    def person_info(self,name,age):
        print('Inside person class')
        print('Name: ',name, 'Age:', age)

#parent class 2
class Company:
    def company_info(self,c_name,location):
        print('Inside company class')
        print('Company name: ',c_name,'Company location: ',location)

#child class
class Employee(Person,Company):
    def employee_info(self,salary,skill):
        print('Inside employee class')
        print("Employee salary: ",salary, "skills: ",skill)

#Create object of Employee
emp = Employee()

#Access person's and company's info using employee info
emp.person_info('Atharva', 20)
emp.company_info('Nvidia','las_vegas')
emp.employee_info('1000000$','ML engineer')




#hybrid inheritance

class Vehicle(): #parent
    def vehicle_info(self):
        print("In vehical class")

class Car(Vehicle):    #child
    def car_info(self):
        print ('In child car class')

class Truck(Car):   #child
    def truck_info(self):
        print('Inside Truck class')

class Sports_car(Truck,Vehicle):
    def sports_car_info(self):
        print('Inside sports car class')


#create obj of sports car
s_car = Sports_car()

#Access vehicle's and car's info using sports car info
s_car.vehicle_info()
s_car.car_info()
s_car.sports_car_info()
s_car.truck_info()