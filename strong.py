import math
n=int(input("Enter n = "))
r=0
f=0
n1=n
while n!=0:
    t=math.floor(n%10)
    r=r+t
    n=math.floor(n/10)
    fact=1
    i=1
    while i<=r:
        fact=fact*i
        i+=1
    f=f+fact
    r=0

if f==n1:
    print("strong number")
else:
    print("Not strong number")
        
    
