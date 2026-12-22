from datetime import datetime
while True:
    print("1 IS SAVING ACCOUNT")
    print("2 IS CURRENT ACCOUNT")

    n = int(input("Enter your choice : "))

    if n==1 or n==2:
        if n == 1:
            a = 20000
            print(a)
            break
        else:
            a = 30000
            print(a)
            break
    else:
        print("Enter valide choice :")
    
while True:

    passw = input("Enter password :")
    al=0
    di=0
    valid=True

    for i in passw:
        aa=ord(i)
        if (65<=aa<=90) or (97<=aa<=122):
            al+=1
        elif (48<=aa<=57):
            di+=1
        else:
            valid=False
            break

    if al>0 and di>0 and valid:
        print("success")
        break
    else:
        print("not")
        
c = 1
while c <= 3:
    password = input("Enter confirm password : ")

    if passw == password:
        print("YOUR ACCOUNT IS OPEN SUCCESSFULLY..!")
        break
    else:
        c += 1
        if c <= 3:
            print("WRONG PASSWORD...")
        else:
            print("EXIT")
            exit()

transactions = []
while True:

    print("1. Withdraw")
    print("2. Deposit")
    print("3. Check Balance")
    print("4. Change Password")
    print("5. Print Passbook")
    print("6. Exit")

    n1 = input("Enter your choice : ")

    # Withdraw
    if n1 == "1":
        password = input("Enter password : ")
        c = 1
        while c <= 3:
            password = input("Enter confirm password : ")

            if passw == password:
                print("OPEN YOUR ACCOUNT...!")

                break
            else:
                c += 1
                if c <= 3:
                    print("WRONG PASSWORD...")
                else:
                    print("EXIT")
                    exit()


        if password == passw:
            wid = int(input("Enter withdraw amount : "))

            if a - wid >= 5000:
                a -= wid

                dt = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                transactions.append(
                    f"Withdraw  ₹{wid}  Balance: ₹{a}  {dt}"
                )


                print("WITHDRAW SUCCESSFUL")
                print("Balance =", a)
            else:
                print("Minimum balance ₹5000 required.")
        else:
            print("Wrong Password")

    # Deposit
    elif n1 == "2":
        password = input("Enter password : ")
        c = 1
        while c <= 3:
            password = input("Enter confirm password : ")

            if passw == password:
                print("OPEN YOUR ACCOUNT...!")
                break
            else:
                c += 1
                if c <= 3:
                    print("WRONG PASSWORD...")
                else:
                    print("EXIT")
                    exit()
        if password == passw:
            dep = int(input("Enter deposit amount : "))

            if dep <= 25000:
                a += dep
                dt = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                transactions.append(
                    f"Deposit  ₹{dep}  Balance: ₹{a}  {dt}"
                )
                print("DEPOSIT SUCCESSFUL")
                print("Balance =", a)
            else:
                print("Maximum deposit limit is ₹25000")
        else:
            print("Wrong Password")
     # Check Balance
    elif n1 == "3":
        print("Current Balance =", a)

    # Change Password
    elif n1 == "4":
        password = input("Enter old password : ")

        if password == passw:
            passw = input("Enter new password : ")
            pp=input("Confirm new password : ")
            if passw == pp:
                print("Password changed successfully")
            else:
                print("Password does not match")
        else:
            print("Wrong Password")

    # Passbook
    elif n1 == "5":
        if len(transactions) == 0:
            print("No Transactions Found")
        else:
            for t in transactions:
                print(t)
        print("Current Balance :", a)

    # Exit
    elif n1 == "6":
        print("Thank You For Visit!")
        break

    else:
        print("Invalid Choice")