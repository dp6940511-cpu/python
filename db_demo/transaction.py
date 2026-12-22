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
        name=input("Enter name =") 
        password=input("Enter password =")
        balance=int(input("Enter balance ="))
        sql="insert into bank(name,password,balance) values(%s,%s,%s)"
        mycursor.execute(sql,(name,password,balance))
        conn.commit()
        print(mycursor.rowcount,"record inserted")

    elif ch==2:
        name=input("Enter name =")
        password=input("Enter password =")
        c_sql="select * from bank where name=%s and password=%s"
        mycursor.execute(c_sql,(name,password))
        myresult=mycursor.fetchone()
        if myresult:
            print("Login successful")
            print("Your balance : ", myresult[3])
        else:
            print("Login failed")

        c=int(input("1. Deposite\n2. Withdraw\nEnter your choice ="))
        if c==1:
            amount=int(input("Enter amount to deposite ="))
            r=myresult[3]
            if myresult[3] <= 25000:
                r += amount
            d_sql="insert into bank_transaction (user_id,transaction,amount,balance) values (%s, %s, %s, %s)"
            mycursor.execute(d_sql,(myresult[0],'Deposit', amount, r))
            conn.commit()
            print(mycursor.rowcount,"record updated")
        elif c==2:
            amount=int(input("Enter amount to withdraw =")) 
            r=myresult[3]
            if myresult[3] - amount >= 5000:
                r -= amount
            w_sql="insert into bank_transaction (user_id,transaction,amount,balance) values (%s, %s, %s, %s)"
            mycursor.execute(w_sql,(myresult[0],'Withdraw', amount, r))
            conn.commit()
            print(mycursor.rowcount, "record updated")
        else:
            print("Enter right choice..!")

    elif ch==3:
        print("Thank you")
        break
