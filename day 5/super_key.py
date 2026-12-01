#use of super keyword.

class Company():
    def get_Company_name(self):
        print("In parent class company")
        return 'Amazone'

class Employee(Company):
    def info(self):
        # calling the supercalss method using super() func
        c_name = super().get_Company_name()
        print("Atharva works at: ",c_name)

#Creating obj of a child class
emp = Employee()
emp.info()
emp.get_Company_name()