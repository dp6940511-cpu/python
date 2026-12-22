s=set()

for i in range(1,21):
    c=0
    for j in range(1,i+1):
        if i%j==0:
            c+=1

    if c<=2:
        s=i
        print(s)
