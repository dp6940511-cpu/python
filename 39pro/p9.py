s = input("Enter a string: ")

x="" 
for i in s:
    if i not in x:
        c=0
        for j in s:
            if i==j:
                c+=1
        print(i,'=',c)
        x+=i