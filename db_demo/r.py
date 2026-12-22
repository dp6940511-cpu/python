import mysql.connector as con

conn=con.connect(host="localhost",user="root",password="",database="data_science")
if conn.is_connected():
    print('connected')
else:
    print('not')
mycursor=conn.cursor()
name=input("enter name=")

c_sql="select * from s_data where name=%s"
mycursor.execute(c_sql,(name,))
data=mycursor.fetchall()

if data:
    print("Name already exists...!")
else:
    s1=int(input("enter sub1 = "))
    s2=int(input("enter sub2 = "))
    s3=int(input("enter sub3 = "))
    s4=int(input("enter sub4 = "))
    s5=int(input("enter sub5 = "))

    mi=min(s1,s2,s3,s4,s5)
    ma=max(s1,s2,s3,s4,s5)

    total=s1+s2+s3+s4+s5

    avg=total/5

    if avg>85:
        g="A"
    elif avg>70:
        g="B"
    elif avg>60:
        g="C" 
    elif avg>45:
        g="D"
    else:
        g="E"

    cnt=0;

    if s1<35:
        cnt+=1;
    if s2<35:
        cnt+=1;
    if s3<35:
        cnt+=1;
    if s4<35:
        cnt+=1;
    if s5<35:
        cnt+=1;

    if cnt==0:
        r="PASS"
    elif cnt<=2:
        r="ATKT"
    else:
        r="FAIL"

    sql="insert into s_data(name,s1,s2,s3,s4,s5,min,max,total,avg,grade,result) values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
    mycursor.execute(sql, (name, s1, s2, s3, s4, s5, mi, ma, total, avg, g, r))
    conn.commit()
    print(mycursor.rowcount,' record inserted')