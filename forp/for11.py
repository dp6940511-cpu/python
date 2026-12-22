
for i in range(1,6):
    for s in range(5-i,0,-1):
        print("-",end="")
    for j in range(i,i*2):
        print(j,end="")
    print("")

n=1
for i in range(1,6):
    n=n+2
    for j in range(n,i+1):
        print(j,end="")
    print("")
