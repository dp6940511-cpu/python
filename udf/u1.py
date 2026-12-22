# for example
# def get(a,b):
#     print("getdata")
#     print("A :",a,"B :",b)
#     c=a+b
#     print("Sum of the digits :",c)
#     return c

# x=get(45,5)
# print("Sum of the digits :",x)


#find min max
# def get():
#     a=199
#     b=9
#     print(min(a,b))
#     print(max(a,b))

# get()

# #even odd
# def even_odd():
#     n=int(input("n :"))
#     if n%2==0:
#         print("Even number")
#     else:
#         print("Odd number")

# even_odd()

#factorial
# def fact():
#     factorial=1
#     n=int(input("n :"))
#     for i in range(1,n+1):
#         factorial=i*factorial
#     print(factorial)
# fact()

#prime number
# def prime():
#     c=0
#     n=int(input("n :"))
#     for i in range(1,n):
#         if n%i==0:
#             c+=1
#     if c<2:
#         print("Prime number")
#     else:
#         print("Not prime number")

# prime()

#reverse string
# def rev(x):
#     r=""
#     for i in x:
#         r=i+r
#     print(r)

# rev("hello")

#count vowels
# def vowel(x):
#     w="aeiouAEIOU"
#     c=0
#     for i in x:
#         if i in w:
#             c+=1
#     print(c)
# vowel("hello good morning")

#sum of list
# def get(list):
#     return sum(list)

# x=get([1,3,5,9])
# print(x)

#pelindrome
# def pel(x):
#     r=""
#     for i in x:
#         r=i+r
#     if x==r:
#         print("pelindrome")
#     else:
#         print("Not pelindrome")
#     print(r)

# pel("php")

#largest
# def lar(list):
#     return max(list)

# x=lar([22,88,9,56,34])
# print(x)

#minimum
# def minimum(list):
#     return min(list)

# x=minimum([22,88,90,45,8])
# print(x)

#sum of digit
# import math
# def sum_digit(x):
#     s=0
#     while x!=0:
#         r=math.floor(x%10)
#         s=s+r
#         x=math.floor(x/10)
#     print(s)

# sum_digit(1234)

# length
# def word(x):
#     return len(x)

# s=word("hello")
# print(s)

# check leap year
# def ly():
#     year=int(input("Enter year :"))
#     if year%4==0:
#         print("leap year")
#     else:
#         print("not leap year")

# ly()

# multiplication table
# def table():
#     n=int(input("n :"))
#     for i in range(1,11):
#         print(n,"x",i,"=",n*i)

# table()

# squre root
# import math
# def root():
#     n=int(input("n :"))
#     return math.sqrt(n)

# x=root()
# print(x)

# pow
# def power():
#     n=int(input("n :"))
#     p=int(input("p :"))
#     print(pow(n,p))

# power()