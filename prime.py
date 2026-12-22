n=int(input("value of n = "))

i=1
cnt=0
while i<=n:
    if n%i==0:
        cnt=cnt+1
    else:
        cnt=cnt+1
    i=i+1

if cnt<=1:
    print("this number is prime number")
else:
    print("this number is not prime number")
