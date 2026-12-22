l=[56,89,98,89,77,66,55,66,98]
ll=[]
n=len(l)

for i in range(n):
    for j in range(i+1,n):
        if l[i]==l[j]:
            t=0
            for s in range(len(ll)):
                if l[j]==ll[s]:
                    t=1

            if t==0:
                ll+=[l[j]]

for i in range(n):
    t=0
    for j in range(i):
        if l[i]==l[j]:
            t=1

    if t==0:
        print(l[i],end=" ")

