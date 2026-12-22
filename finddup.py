l=[90,89,78,89,91,90,56,32,65,56]
print(l)
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]==l[j]:
            print(l[j])
