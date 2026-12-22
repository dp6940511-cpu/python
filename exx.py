import math
n=int(input("Enter value of n = "))
n1=n
r=0
b=0
while n>0:
    t=math.floor(n%10)
    b=b+1
    n=math.floor(n/10)

a=n1
while n1>0:
    d=math.floor(n1%10)
    r=r+math.pow(d,b)
    n1=math.floor(n1/10)

if r==a:
    print("This number is armstrong number")
else:
    print("This number is not armstrong number")
