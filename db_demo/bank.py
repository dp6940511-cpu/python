import mysql.connector as con
conn=con.connect(host="localhost",user="root",password="",database='data_science')
if conn.is_connected():
    print('connected')
else:
    print('not')
mycursor=conn.cursor()

while True:
    print("1. Create Account")
    print("2. Login")
    print("3. Exit")

    ch=int(input("Enter your choice="))

    if ch==1:
        name=input("enter name=")
        password=input('enter password=')
        balance=int(input('enter balance='))
        sql="insert into bank(name,password,balance) values(%s,%s,%s)"
        mycursor.execute(sql,(name,password,balance))
        conn.commit()
        print(mycursor.rowcount,' record inserted')

    elif ch==2:
        name=input("enter name=")
        password=input('enter password=')
        c_sql="select * from bank where name=%s and password=%s"
        mycursor.execute(c_sql,(name,password))
        myresult=mycursor.fetchone()
        if myresult:
            print("login successful")
        else:
            print("login failed")

    elif ch==3:
        print("Thank you")
        break
