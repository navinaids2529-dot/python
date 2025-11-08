import sqlite3
try:
    connection=sqlite3.connect("navin_db.db")
    cursor=connection.cursor()
    filter_query="SELECT name,email,course,cgpa FROm students Where course=?"
    filter_value=('MCA',)
    cursor.execute(filter_query,filter_value)
    result=cursor.fetchall()
    for row in result:
        print(row)
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()