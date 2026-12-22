n=input("Enter string : ")

mm=""
for i in n:
    mm=i+mm
if n==mm:
    print("palindrome")
else:
    print("not palindrome")