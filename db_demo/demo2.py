import mysql.connector as con
mydb=con.connect(host='localhost',user='root',password='',database='data_science')
mycursor=mydb.cursor()
mycursor.execute("SHOW TABLES")
for i in mycursor:
    print(i)