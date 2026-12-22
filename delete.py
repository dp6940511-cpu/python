l=[56,89,45,78,23,28,91,49] 

for i in range(len(l)):
    if l[i]==23:
        for j in range(i,len(l)-1):
            l[j]=l[j+1]
for i in range(len(l)-1):
    print(l[i])
