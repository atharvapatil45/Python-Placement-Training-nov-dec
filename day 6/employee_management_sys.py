'''class Employee():
    def __init__(self,name,emp_id, experience,):
        self.name = name
        self.emp_id = emp_id
        self.experience = experience

    def display(self):
        print(f"Name = {self.name}")
        print(f"Employee ID = {self.emp_id}")
        print(f"Experience = {self.experience}")
        
class EmployeeManagementSystem():
    def __init__(self):
        self.employeelist = []

    def add_employee(self,name,emp_id,experience):
        employee = Employee(name,emp_id,experience)
        self.employeelist.append(employee)
        return True

    def display_employees(self):
        for employee in self.employeelist:
            employee.display()

    def find_employee(self,emp_id):
        for employee in self.employeelist:
            if employee.emp_id == emp_id:
                employee.display()
                return employee
            
    def modify_employee(self,emp_id,new_name,new_experience):
        for employee in self.employeelist:
            if employee.emp_id == emp_id:
                employee.name = new_name
                employee.experience = new_experience
                print(f"Employee with ID {emp_id} has been modified.")
                return True
        print(f"Employee with ID {emp_id} not found.")
        return False

def main():
    system = EmployeeManagementSystem()

    system.add_employee("Atharva",31,'10yrs')
    system.add_employee("Sidd", 38, '9yrs')
    system.add_employee("john",22, '7yrs')
    # system.display_employees()
    system.find_employee(int(input(f"Enter an employee ID: ")))

    system.modify_employee(int(input(f"Enter an employee ID to modify: ")), input(f"Enter new name: "), input(f"Enter new experience: "))   
    

if __name__ == "__main__":
    main()'''


#using while loop
class Employee():
    def __init__(self,emp_name,emp_id,emp_dept):
        self.emp_name = emp_name
        self.emp_id = emp_id
        self.emp_dept = emp_dept

    def display(self):
        print(f"Name = {self.emp_name}")
        print(f"Employee Id = {self.emp_id}")
        print(f"Department = {self.emp_dept}")
        
class EmployeeManagementSystem():
    def __init__(self):
        self.employeelist = []

    def add_employee(self):
        emp_name = input("Enter employee name: ")
        emp_id = input("Enter employee id: ")
        emp_dept = input("Enter department: ")
        employees = Employee(emp_name,emp_id,emp_dept)
        self.employeelist.append(employees)
        print("Employee added successfully")
        return True

    def display_employee(self):
        for employees in self.employeelist:
            employees.display()
            print("--------------------------")

    def find_employee(self):
        emp_id = input("Enter employee id to search: ")
        for employee in self.employeelist:
            if employee.emp_id == emp_id:
                employee.display()
                return employee
        print("Employee not found")
        return None

def main():
    system = EmployeeManagementSystem()
    while True:
        print("---------- Menu ----------")
        print("1. Add new employee")
        print("2. Find employee from list")
        print("3. Display employee list")
        print("4. Exit")
        todo = int(input("Enter your choice: "))
        if todo == 1:
            system.add_employee()
        elif todo == 2:
            system.find_employee()
        elif todo == 3:
            system.display_employee()
        elif todo == 4:
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()