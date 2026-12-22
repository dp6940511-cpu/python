# zero division error
# a=12
# b=0
# try:
#     c=a/b
#     print(c)
# except ZeroDivisionError:
#     print("can not divide by zero")

# name error
# a=3
# try:
#     c=a+b
#     print(c)
# except NameError:
#     print("variable cannot define")

# type error
# a=23
# b="hello"
# try:
#     c=a+b
#     print(c)
# except TypeError:
#     print("opretion between different data typr")

# value error

# try:
#     a=int("hello")
#     print(a)
# except ValueError:
#     print("Enter valide data type value")

# index error
# a="hello"
# try:
#     print(a[5])
# except IndexError:
#     print("Enter valide index")

# keyerror
# d={"name":"ruhi","age":"19"}
# try:
#     print(d["salary"])
# except KeyError:
#     print("check key")

# attribute error
# d="hello"
# try:
#     d.add("a")
# except AttributeError:
#     print("this method does not exist")

## import error
# from math import sqrt
# a=123
# try:
#     c=math.floor(a%10)
#     print(c)
# except ImportError:
#     print("Importing a module that cannot be found")

# file error
# try:
#     file=open("data.txt","r")
#     print(file.read())
# except FileNotFoundError:
#     print("file does not found")

#overflow error
# import math
# try:
#     print(math.exp(756))
# except OverflowError:
#     print("Result too large to be represented")

#memory error
# try:
#     b=[0]*(1**10)
#     print(b)
# except MemoryError:
#     print("Memory out of range")

#recursion error
# try:
#     def disp():
#         print("hello")
#         disp()
#         disp()

#     disp()
# except RecursionError:
#     print("Maximum recursion depth exceeded")

# keyboardinterrupt
# try:
#     while True:
#         pass
# except KeyboardInterrupt:
#     print("User interrupts program (Ctrl + C)")

# EOF error
# try:
#     name = input("Enter your name: ")
#     print(name)
# except EOFError:
#     print("Input function reaches end of file")

# assertion error
# try:
#     x=5
#     assert x>15
# except AssertionError:
#     print("Assertion statement fails")

# runtime error
# try:
    # raise RuntimeError("error")
# except RuntimeError:
    # print("Generic runtime error")

# permision error
# file = open("protected_file.txt", "w")

# stopiteration
# try:
#     n=iter([10,20,30])
#     print(next(n))
#     print(next(n))
#     print(next(n))
#     print(next(n))
#     print(next(n))
# except StopIteration:
#     print("No more items in an iterator")

# 