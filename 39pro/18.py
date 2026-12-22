f=open("student_management.txt","a")
while True:
    print("1. add record")
    print("2. Display record")
    print("3. Exit")

    n=int(input("Enter n : "))

    if n==1:
        rn=int(input("Enter roll no. :"))
        name=input("Name : ")
        course=input("Course :")
        marks=int(input("Marks : "))
        att=int(input("Attendance : "))
        if f.tell()==0:
            f.write(f"Rn\tName\t\t\tCourse\t\t\tMarks\tAttendance")
        f.write(f"\n{rn}\t{name}\t\t{course}\t\t{marks}\t\t{att}")

    elif n==2:
        f=open("student_management.txt","r")
        print(f.read())
        # f.close()

    elif n==3:
        print("Thank you for visiting...")
        exit()

    else:
        print("Enter Right number...!")
