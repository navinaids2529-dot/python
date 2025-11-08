import sqlite3
try:
    connection=sqlite3.connect("navin_db.db")
    cursor=connection.cursor()
    insert_table_query="""
        INSERT INTO students(name,email,course,cgpa) VALUES(?,?,?,?)
        """
    student_data=("John","John@gmail.com","MCA",8.9)
    cursor.execute(insert_table_query,student_data)
    connection.commit();
    print("student data inserted successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()