print("1 IS SAVING ACCOUNT")
print("2 IS CURRENT ACCOUNT")
n=int(input("Enter your choice :"))

if n==1:
    a=20000
    print(a)
if n==2:
    a=30000
    print(a)

passw="dhruvi123"

c=1
while c<=3:
    password=input("Enter password :")
    if passw==password:
        # p=input("Enter confirm password :")
        print("YOUR ACCOUNT IS OPEN SUCCESSFULLY..!")
        break
    else:
        c+=1
        if c<=3:
            print("WRONG PASSWORD... ENTER YOUR PASSWORD AGAIN!")
        else:
            print("EXIT")

print("1. widraw")
print("2. deposite")
print("3. check balance")
print("4. change password")
print("5. print passbook")
print("6.exit")

n1=input("Enter your choice :")
aa=a
if n1=="1":
    c=1
    while c<=3:
        password=input("Enter password :")
        if passw==password:
            wid=int(input("Enter your widraw amount :"))
            totalA=a-5000
            if totalA>=wid:
                print("YOUR ACCOUNT IS WIDRAW...")
                totalAM=aa-wid
                print(totalAM)
            break
        else:
            c+=1
            if c<=3:
                print("WRONG PASSWORD...")
            else:
                print("EXIT")

if n1=="2":
    c=1
    while c<=3:
        password=input("Enter password :")
        if passw==password:
            dep=int(input("Enter your deposite amount :"))
            a+=dep
            print(a)
            print("YOUR ACCOUNT IS DEPOSITE")
            break
        else:
            c+=1
            if c<=3:
                print("WRONG PASSWORD...")
            else:
                print("EXIT")

if n1=="4":
    c=1
    while c<=3:
        password=input("Enter password :")
        if passw==password:
            dep=int(input("Enter your deposite amount :"))
            a+=dep
            print(a)
            print("YOUR ACCOUNT IS DEPOSITE")
            break
        else:
            c+=1
            if c<=3:
                print("WRONG PASSWORD...")
            else:
                print("EXIT")