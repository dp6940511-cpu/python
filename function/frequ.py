l=[90,89,78,90,91,90,32,89,65,90,56]
print(l)
y=0
for i in range(len(l)):
    c=0
    for j in range(i+1,len(l)):
        if l[i]==l[j]:
            c+=1
            l[y]=l[j]
    print(l[y],c)
        #if c>1:
            #print(c)
