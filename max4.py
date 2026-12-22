a=int(input("value of a = "))
b=int(input("value of b = "))
c=int(input("value of c = "))
d=int(input("value of d = "))

print("a = ",a)
print("b = ",b)
print("c = ",c)
print("d = ",d)

if a>b:
    if a>c:
        if a>d:
            print("a is max")
        else:
            print("d is max")
    else:
        if c>d:
            print("c is max")
        else:
            print("d is max")
else:
    if b>c:
        if b>d:
            print("b is max")
        else:
            print("d is max")
    else:
        if c>d:
            print("c is max")
        else:
            print("d is max")
