# import pandas as pd

# df = pd.read_csv("thyroid_dataset.csv")

# print(df.head())

import mysql.connector 
from mysql.connector import Error

# try:
#     connection=mysql.connector.connect(
#         host="localhost",
#         user="root",
#         password="root4500",
#         database="employeedb"
#     )

#     if connection.is_connected():
#         cursor = connection.cursor()
# insert_query = "INSERT INTO Employees(FirstName, LastName, Email, Salary, Gender, DepartmentID)VALUES('Atharva','Patil', 'atharvapatil45@gmail.com', 1000000, 'm', 1)"
#  single row
#         insert_query = """INSERT INTO departments
#                         (departmentid, departmentname, location)
#                         VALUES(%s,%s,%s)"""
#         values = ("11", "AI", "mumbai")
#         cursor.execute(insert_query,values)
#         connection.commit()

# #adding multiple rows

#     insert_query = """INSERT INTO departments
#                     (departmentid, departmentname, location)
#                     VALUES(%s,%s,%s)"""
#     values =[
#          ("8", "ML", "pune"),
#          ("9", "ds","delhi"),
#          ("10","PR","Goa")]
#     cursor.executemany(insert_query,values)
#     connection.commit()

try:
    connection=mysql.connector.connect(
        host="localhost",
        user="root",
        password="root4500",
        database="employeedb"
    )

    if connection.is_connected():
        cursor = connection.cursor()
        #query = "UPDATE employees SET LastName = 'Mokal' where FirstName = 'Atharva' "
        # Parent_query = "DELETE from employee_project  where EmployeeID = 1"
        # cursor.execute(Parent_query)
        # connection.commit()
        # c_query = "DELETE from employees where FirstName = 'Rahul'"
        # cursor.execute(c_query)
        # connection.commit()

        # cursor.execute("SELECT *  from departments")
        # myresult = cursor.fetchall()
        # for data in myresult:
        #     print(data)

        # cursor.execute("SELECT *  from departments where location ='Delhi'")
        # myresult = cursor.fetchall()
        # for data in myresult:
        #     print(data)

        # cursor.execute("Select * from employees order by firstname")
        # myresult = cursor.fetchall()
        # for data in myresult:
        #     print(data)

        # cursor.execute("""SELECT e.FirstName, ep.EmployeeID
        #                 FROM employees e
        #                 INNER JOIN Employee_Project ep
        #                 ON e.EmployeeID = ep.EmployeeID""")
        # myresult = cursor.fetchall()
        # for data in myresult:
        #     print(data)
        


except Error as e :
    print("Error occured: {e}")



finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("Mysql connection is close")

