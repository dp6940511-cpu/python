# l=[1,2,3,4,5]
# ll=[]
# for i in l:
#     ll.append(i*i)

# print(ll)

# l=[1,2,3,4,5]
# integers=list(map(int, l))
# print(integers)

# l=[1,2,3,4,5]
# def get(list):
#     return list**2

# value=map(get,l)

# for i in value:
#     print(i)

# l=[1,2,3,4,5]

# value=map(lambda list:list**2,l)
# print(value)

# for i in value:
#     print(i)

# l=['gautam','vivek','sailesh']
# ll=map(lambda list:list.capitalize(),l)
# print(list(ll))

# list = [1, 2, 3, 4, 5]
# list1 = [i**2 for i in list]
# print(list1)


# def x(a):
#     return a+1
# sum = x(10)
# print(sum)

# x = lambda a, b, c : a + b + c
# print(x(5, 6, 2))

# def get_sequence_upto(x):
#     for i in range(x):
#         yield i

# a=get_sequence_upto(10)
# for i in a:
#     print(i)


def mygenerator():
    print('First item')
    yield 10
    print('Second item')
    yield 20
    print('Last item')
    yield 30
gen = mygenerator()
for i in gen:
    print(i)