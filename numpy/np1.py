import numpy as np
##1
# a=np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20])
# print(a.reshape(4,5))

##2
# a=np.array([10,15,20,25,30,35])
# print("A > 20 :",np.where(a>20))
# print(a[a>20])

##3
# a=np.array([1,2,3])
# b=np.array([4,5,6])

# print("A + B :\n",a+b)
# print("A - B :\n",b-a)
# print("A * B :\n",b*a)
# print("A / B :\n",b/a)

##4
# a=np.array([1,2,3,4,5,6,7,8,9,10])
# a[a%2!=0]=-1
# print(a)

##5
# a=np.array([1,2,3,4,5])
# print(a[::-1])

# ##6
# a=np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]])
# print(a)
# print("\n",np.diag(a))

##7
# a=np.array([1,3,5,7,9,2,5,3])
# U,C=np.unique(a,return_counts=True)
# print("Unique Elements : ",U)
# print("Count unique element : ",C)

##8
# a=np.array([10,20,30,40,50])
# a[a<50]=0
# print(a)

##9
# a=np.array([1,4,6,7,9,3])
# i=np.argmax(a)
# print(i)

##10
# a=np.array([[1,2,3],[4,5,6]])

# print("Sum of colunm : ",np.sum(a,axis=0))
# print("Sum of row : ",np.sum(a,axis=1))

##11
# a=np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(a.reshape(3,-1))

##12
# a=np.array([1,4,5,6,7,8,9,10])
# c=np.sum(a%3==0)
# print(c)

##13
# a=np.array([[1,3,2],[6,4,5],[8,7,9]])
# s=np.sort(a)
# print(s)


