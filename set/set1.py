s=set()

for n in range(1,100):
    cnt=0
    for i in range(1,n+1):
        if n%i==0:
            cnt+=1

    if cnt<=2:
        s.add(n)

print(s)