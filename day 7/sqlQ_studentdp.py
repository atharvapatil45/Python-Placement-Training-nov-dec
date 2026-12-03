import mysql.connector 
from mysql.connector import Error

try:
    connection=mysql.connector.connect(
        host="localhost",
        user="root",
        password="root4500",
        database="university_db"
    )

    if connection.is_connected():
        cursor = connection.cursor()

#single q
        query1 ="""INSERT into students(student_id, student_name, gender, city, dept_id, admision_yr)
                VALUES(111, 'Atharva Patil', 'male','Navi_mumbai',10, 2024)"""
        cursor.execute(query1)
        connection.commit()

#multi que
        query2 = """INSERT into students(student_id, student_name, gender, city, dept_id, admision_yr)
                VALUES(%s,%s,%s,%s,%s,%s)"""

        values = [
            (112, 'sidd Patil', 'male','Navi_mumbai',4, 2022),
            (113, 'siddhi naik', 'female','mumbai',10, 2024),
            (114, 'parnay more', 'male','Navi_delhi',4, 2023)

            ]
        cursor.execute(query2,values)
        connection.commit()

#Update query
        query3 = "UPDATE students SET admision_yr = 2025 where student_name = 'Atharva Patil' "
        cursor.execute(query3)
        connection.commit()

#select all Q
        cursor.execute("SELECT *  from students")
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)

#order by
        cursor.execute("Select * from students order by student_name")
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)


#joins 
        cursor.execute("""SELECT s.student_name, d.dept_name
                    FROM students s
                    INNER JOIN Department d
                    ON s.dept_id = d.dept_id""")
        myresult = cursor.fetchall()
        for data in myresult:
            print("--------------------------inner join-----------------------")
            print(data)


    

except Error as e :
    print("Error occured: {e}",e)



finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("Mysql connection is close")
        

