import math
rn=int(input("Enter roll no. :"))
name=input("Enter name :")
s1=int(input("Enter sub1 :"))    
s2=int(input("Enter sub2 :"))    
s3=int(input("Enter sub3 :"))    
s4=int(input("Enter sub4 :"))    
s5=int(input("Enter sub5 :"))    

total=s1+s2+s3+s4+s5

per=total/5

print(total)
print(per)
print(max(s1,s2,s3,s4,s5))
print(min(s1,s2,s3,s4,s5))

if per>=90:
    print("A grade")
elif per>=80:
    print("B grade")
elif per>=70:
    print("C grade")
elif per>=50:
    print("D grade")
else:
    print("E grade") 

c=0
if s1<35:
    c+=1
if s2<35:
    c+=1
if s3<35:
    c+=1
if s4<35:
    c+=1
if s5<35:
    c+=1


if c==0:
    print("PASS")
elif c<=2:
    print("ATKT")
else:
    print("FAIL")