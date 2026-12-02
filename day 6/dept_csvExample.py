import pandas as pd

df = pd.read_csv("thyroid_dataset.csv")

print(df.head())

import mysql.connector 
from mysql.connector import Error

try:
    connection=mysql.connector.connect(
        host="localhost",
        user="root",
        password="root4500",
        database="employeedb"
    )

    if connection.is_connected():
        cursor = connection.cursor()
        insert_query = "INSERT INTO Employees(FirstName, LastName, Email, Salary, Gender, DepartmentID)VALUES('Atharva','Patil', 'atharvapatil45@gmail.com', 1000000, 'm', 1)"
        cursor.execute(insert_query)
        connection.commit()

except Error as e :
    print("Error occured: {e}")



finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("Mysql connection is close")