import math
n=int(input("Enter value of n : "))
t=n
sum=0


for i in range(n):
    r=math.floor(n%10)
    sum=sum+(r*r*r)
    n=math.floor(n/10)


if sum==t:
    print("Armstrong")
else:
    print("Not armstrong")
