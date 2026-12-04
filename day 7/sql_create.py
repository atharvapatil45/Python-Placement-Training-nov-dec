import mysql.connector 
from mysql.connector import Error

try:
    connection=mysql.connector.connect(
        host="localhost",
        user="root",
        password="root4500",
        database="hospitaldb"
    )

    if connection.is_connected():
        cursor = connection.cursor()

        query1 = """CREATE database hospitaldb"""
        cursor.execute(query1)
        connection.commit()
        print("Database created successfully")


        query2 = "use hospitaldb"
        cursor.execute(query2)
        connection.commit()

        query3 = """CREATE table Hospital(
                    dr_name varchar(90) NOT NULL,
                    dr_id INT PRIMARY KEY,
                    p_name varchar(100),
                    p_id INT,
                    dr_exp INT)"""
        cursor.execute(query3)
        connection.commit()
        print("Table created successfully")

        query4 = "drop table Hospital"
        cursor.execute(query4)
        connection.commit()
        print("Table droped successfully")

        query5 = "drop database hospitaldb"
        cursor.execute(query5)
        connection.commit()
        print("Database droped successfully")
        

except Error as e :
    print("Error occured: {e}",e)



finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("Mysql connection is close")