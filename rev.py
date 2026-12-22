import math
n=int(input("value of n = "))
r=0

while n>0:
    t=math.floor(n%10)
    r=r*10+t
    n=math.floor(n/10)


print(r)
