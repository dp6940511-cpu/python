# import mysql.connector as con
# conn=con.connect(host="localhost",user="root",password="",database="data_science")
# if conn.is_connected():
#     print('connected')
# else:
#     print('not')

# mycursor=conn.cursor()

# sql="insert into user(name,contact) values('neha','12345')"

# mycursor.execute(sql)
# conn.commit()

# show table
# import mysql.connector as con
# mydb=con.connect(host='localhost',user='root',password='',database='data_science')
# mycursor=mydb.cursor()
# mycursor.execute("SHOW TABLES")
# for i in mycursor:
#     print(i)


# import mysql.connector as c
# mydb=c.connect(host='localhost',user='root',password='',database='data_science')
# mycursor=mydb.cursor()
# mycursor.execute("ALTER TABLE user ADD COLUMN gender VARCHAR(100)")

# import mysql.connector as c
# mydb=c.connect(host='localhost',user='root',password='',database='data_science')
# mycursor=mydb.cursor()
# mycursor.execute('create table student(id INT AUTO_INCREMENT PRIMARY KEY,name VARCHAR(100),contact VARCHAR(100),email VARCHAR(100),password VARCHAR(100))')

# import mysql.connector as con
# mydb=con.connect(host="localhost",user="root",password="")
# mycursor=mydb.cursor()
# mycursor.execute("create database ss")

# import mysql.connector as con
# conn=con.connect(host="localhost",user="root",password="",database='data_science')
# if conn.is_connected():
#     print('connected')
# else:
#     print('not')
# mycursor=conn.cursor()
# sql="insert into user(name,contact) values('mohit','9909151897')"
# mycursor.execute(sql)
# conn.commit()
# print(mycursor.rowcount,' record inserted')
# mycursor.close()

# import mysql.connector as con
# conn=con.connect(host="localhost",user="root",password="",database='datavidya')
# if conn.is_connected():
#     print('connected')
# else:
#     print('not')
# mycursor=conn.cursor()
# name=input("enter name=")
# email=input('enter email=')
# contact=input('enter contact=')
# password=input('enter password=')
# sql="insert into student(name,contact, email, password) values(%s,%s,%s,%s)"
# val=(name,contact,email,password)
# mycursor.execute(sql,val)
# conn.commit()
# print(mycursor.rowcount,' record inserted')
# mycursor.close()

import mysql.connector as con
conn=con.connect(host="localhost",user="root",password="",database='data_science')
mycursor=conn.cursor()
sql="select * from user where name='dev'and contact='9909151897'" 
mycursor.execute(sql)
myresult=mycursor.fetchall()
for i in myresult:
    print(i)