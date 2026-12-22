import math
n=int(input("n = "))

i=1
t=n
a=0
while n>0:
    r=math.floor(n%10)
    a=a+(r*r*r)
    n=math.floor(n/10)

if t==a:
    print("this number is armstrong number")
else:
    print("this number is not armstrong nuber")
