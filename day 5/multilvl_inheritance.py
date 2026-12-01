#Multi level inheritance

class Vehicle(): #parent
    def vehicle_info(self):
        print("In vehical class")

class Car(Vehicle):    #child
    def car_info(self):
        print ('In child car class')

class Sports_car(Car):   #child
    def sports_car_info(self):
        print('Inside sport car class')


#create obj of sports car
s_car = Sports_car()

#Access vehicle's and car's info using sports car info
s_car.vehicle_info()
s_car.car_info()
s_car.sports_car_info()



#Q.2 calss mother, calss father inherit from mother and child inherit from father 

#Multi level inheritance

class Mother(): #parent
    def mother_info(self):
        print("Inside mother class")

class Father(Mother):    #child
    def father_info(self):
        print ('Inside father class')

class Child(Father):   #child
    def child_info(self):
        print('Inside child class')


#create obj of sports car
childd = Child()

#Access vehicle's and car's info using sports car info
childd.mother_info()
childd.father_info()
childd.child_info()