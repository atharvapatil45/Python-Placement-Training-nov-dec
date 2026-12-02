class Vehicle(): #parent
    def info(self):
        print("Inside vehical class")

class Car(Vehicle):    #child
    def car_info(self,name):
        print ('Inside child car class', name)

class Truck(Vehicle):   #child
    def truck_info(self,name):
        print('Inside Truck class', name)

obj1 = Car()
obj1.info()
obj1.car_info('BMW')

obj2 = Truck()
obj2.info()
obj2.truck_info('TATA') 


#student management system

class Student:
    def __init__(self,name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name: ", self.name)
        print("Roll number: ",self.roll_no)
        print("Marks: ",self.marks)

class Studet_Management_sys:
    def __init__(self):
        self.student_list = []

    def add_student(self,name,roll_no,marks):
        students = Student(name,roll_no,marks)
        self.student_list.append(students)
        return True


    def display_students(self):
        
        for students in self.student_list:
            students.display()

def main():
    system = Studet_Management_sys()
    system.add_student("Atharva", 31, 95)
    system.display_students()

if __name__ =="__main__":
    main()

#updated
class Student():
    def __init__(self,name,roll_no,marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print(f"Name = {self.name}")
        print(f"Roll No = {self.roll_no}")
        print(f"Marks = {self.marks}")
        
class StudentManagementSystem():
    def __init__(self):
        self.studentlist = []

    def add_student(self,name,roll_no,marks):
        students = Student(name,roll_no,marks)
        self.studentlist.append(students)
        return True

    def display_students(self):
        for students in self.studentlist:
            students.display()

    def find_student(self,roll_no):
        for student in self.studentlist:
            if student.roll_no == roll_no:
                student.display()
                return student



def main():
    system = StudentManagementSystem()
    system.add_student("Atharva",31,100)
    system.add_student("Sidd", 38, 95)
    system.add_student("john",22, 78)
    # system.display_students()
    system.find_student(int(input(f"Enter a roll no: ")))

if __name__ == "__main__":
    main()

