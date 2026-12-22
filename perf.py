n=int(input("Enter value of n = "))
i=1
a=0
while i<n:
    if n%i==0:
       a=a+i
    i+=1

if n==a:
    print("perfect number")
else:
    print("Not perfect number")
