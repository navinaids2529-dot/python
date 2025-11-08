import sqlite3
try:
    connection=sqlite3.connect("navin_db.db")
    cursor=connection.cursor()
    insert_table_query="""
        INSERT INTO students(name,email,course,cgpa) VALUES(?,?,?,?)
        """
    student_records=[
        ("John","John@gmail.com","MCA",8.9),
        ("Jane","Jane@gmail.com","MCA",8.9),
        ("Prakash","prakash@gmail.com","AI&DS",7.2),
        ("Kavitha","kavi@gmail.com","MECH",8.8)
        ]
    cursor.executemany(insert_table_query,student_records)
    connection.commit();
    print("All student records inserted successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()