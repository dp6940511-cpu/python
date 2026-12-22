f=open("rt.txt","a")
# ff=open("rt.txt","w")
rn=int(input("Enter roll no. :"))
s1=int(input("Enter sub1 :"))
s2=int(input("Enter sub2 :"))
s3=int(input("Enter sub3 :"))
s4=int(input("Enter sub4 :"))
s5=int(input("Enter sub5 :"))
name=input("Name = ")

total=s1+s2+s3+s4+s5
print(total)
per=total/5
print(per)

m=max(s1,s2,s3,s4,s5)

mm=min(s1,s2,s3,s4,s5)

if per>=90:
    grade="A"
elif per>=80:
    grade="B"
elif per>=70:
   grade="C"
elif per>=50:
    grade="D"
else:
    grade="E"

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
    result="PASS"
elif c<=2:
    result="ATKT"
else:
    result="FAIL"

if f.tell()==0:
    f.write(f"Rn\tName\tSub1\tSub2\tSub3\tSub4\tSub5\tMax\tMin\tTotal\tPer\t\tGrade\tResult")
f.write(f"\n{rn}\t{name}\t{s1}\t\t{s2}\t\t{s3}\t\t{s4}\t\t{s5}\t\t{m}\t{mm}\t{total}\t\t{per}\t\t{grade}\t{result}")