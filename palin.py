import math
n=int(input("value of n = "))

t=n
a=0

while n>0:
    r=math.floor(n%10)
    a=a*10+r
    n=math.floor(n/10)

if t==a:
    print("this number is palindron number")
else:
    print("this number is not palindron number")
