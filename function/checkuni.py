t=(1,3,4,7,2,4,3,1,5,2,5)
l=list(t)
n=len(l)
for i in range(n):
    for j in range(i+1,n-1):
        if l[i]==l[j]:
            for k in range(j,n-1):
                l[k]=l[k+1]
            n-=1
t=tuple(l)
for i  in range(n-1):
    print(t[i])
if 10 in t:
    print("uniqe")
else:
    print("not")
    
