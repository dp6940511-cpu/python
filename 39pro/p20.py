f=open("bank.txt","a")
while True:
    print("1. Create account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer funds")
    print("5. Check balance")
    print("6. Exit")

    n=int(input("Enter n : "))

    if n==1:
        ac_n=int(input("Enter account no : "))
        name=input("Enter name : ")
        b=int(input("Enter balance : "))
        if f.tell()==0:
            f.write(f"Account No\tName\t\tBalance")
        f.write(f"\n{ac_n}\t\t{name}\t\t{b}")

    elif n==6:
        print("Thank you")
        exit()

    else:
        print("Enter right number")