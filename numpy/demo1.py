import numpy as np

# a=np.array([1,2,3,4,5,6,7,8,9,10])

# print(a[0])
# print(a[-1])
# print(a[1:4])
# print(a[::2])

# a=np.array([[1,2,3],[4,5,6],[7,8,9]])

# print(a[0])
# print(a[-1])
# print(a[0,:])
# print(a[1,:2])
# print(a[:,2])

# a=np.array([[1,2,3],[4,5,6]])

# print(a.reshape(3,2))
# print(a.T)
# print(a.flatten())

# a=np.array([1,2,3])
# b=np.array([[1,2,3],[4,5,6]])

# print("A + B :\n",b+a)
# print("A - B :\n",b-a)
# print("A * B :\n",b*a)
# print("A / B :\n",b/a)

# a=np.array([[1,2,3],[4,5,6]])

# print("Sum axis=0 : ",np.sum(a,axis=0))
# print("Sum axis=1 : ",np.sum(a,axis=1))
# print("Mean axis=0 : ",np.mean(a,axis=0))
# print("Mean axis=1 : ",np.mean(a,axis=1))


# a=np.array([1,2,3,4,5])

# print("A>3:",a>3)
# print("A>=3:",a>=3)
# print("(A>2) & (A<5):",(a>2) & (a<5))
# print("(A==2) | (A==5):",(a==2) | (a==5))


# a=np.array([10,20,30,40,50])

# print("Where A > 25 : ",np.where(a>25))
# print("Square where A > 25 other 0 : ",np.where(a>25,a**2,0))


# print(np.random.seed(0))
# print(np.random.rand(4))
# print(np.random.randint(1,10,5))
# print(np.random.normal(0,1,5))

# a=np.array([[1,2],[3,4]])

# print("Determinant :",np.linalg.det(a))
# print("Inverse :",np.linalg.inv(a))
# print("Matrix Multiplication :",np.dot(a,a))


# a=np.array([[1,2],[3,4]])
# w,v=np.linalg.eig(a)

# print("Eigenvalues :",w)
# print("Eigenvectors :",v)


# a=np.array([[1,2],[3,4]])
# U,s,vt=np.linalg.svd(a)
# print("U : ",U)
# print("a : ",s)
# print("Vt : ",vt)


# a=np.array([1,2,3,4])
# fa=np.fft.fft(a)
# print("FFT : ",fa)
# print("Inverse FFT : ",np.fft.ifft(a))

# a=np.array([1,2,3,4,5,3,7,8,5,4])

# print(np.mean(a))
# print(np.median(a))
# print(np.std(a))
# print(np.var(a))

# a=np.array([1,2,3,4])
# b=np.array([10,20,30,40])
# print(np.add(a,b))

# a=np.array([1,2,3,4])
# b=np.array([10,20,30,40])
# print(np.subtract(a,b))

# a=np.array([1,2,3,4])
# b=np.array([10,20,30,40])
# print(np.multiply(a,b))

# a=np.array([1,2,3,4])
# b=np.array([10,20,30,40])
# print(np.divide(a,b))

# a=np.array([1,2,3,4])
# b=np.array([10,20,30,40])
# print(np.power(b,a))

# a=np.array([1,2,3,4])
# b=np.array([10,20,30,40])
# print(np.sqrt(a))

# a=np.array([1,2,3,4])
# b=np.array([10,20,30,40])
# print(np.exp(b))

# a=np.array([1,2,3,4])
# b=np.array([10,20,30,40])
# print(np.log(b))


# a=np.array([[1,2,3],[4,5,6]])
# b=np.array([10,20,30])
# print(a+b)

# a=np.array([[1,2,3],[4,5,6]])
# print(np.sum(a))
# print(np.prod(a))
# print(np.mean(a))
# print(np.median(a))
# print(np.std(a))
# print(np.var(a))
# print(np.min(a))
# print(np.max(a))
# print(np.argmin(a))
# print(np.argmax(a))


# a=np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(np.sum(a, axis=0))
# print(np.sum(a, axis=1))
# print(np.mean(a, axis=0))
# print(np.mean(a, axis=1))


# a=np.array([[4,2],[2,3]])
# b=np.array([[5,6],[7,8]])
# print(np.linalg.det(a))
# print(np.dot(a,b))
# print(np.matmul(a,b))
# print(np.linalg.inv(a))
# print(np.linalg.solve(a,b))
# print(np.linalg.eig(a))
# print(np.linalg.svd(a))
# print(np.linalg.cholesky(a))
# A = np.array([[1, 2],[3, 4]])
# Q, R = np.linalg.qr(A)
# print(Q)
# print(R)

# a=np.array([1,2,4,6,8,43,7,8,2,9,4,8])
# print(np.sort(a))
# print(np.argsort(a))
# print(np.searchsorted(a,44))
# print(np.unique(a))
# print(np.bincount(a))

# a=np.array([[1,2,3],[4,5,8],[9,7,6]])
# print(a.reshape(3,3))
# print(np.ravel(a))
# print(a.flatten())
# print(np.expand_dims(a, axis=0))
# print(np.squeeze(a))
# print(np.transpose(a))
# print(np.swapaxes(a,0,1))

# a=np.array([1,2,3])
# b=np.array([4,5,6])
# print(np.stack(a))
# print(np.hstack((a,b)))
# print(np.vstack((a,b)))
# print(np.concatenate((a,b)))

# a = np.array([[1,2,3,4],[5,6,7,8]])
# x, y = np.hsplit(a, 2)
# x, y = np.vsplit(a, 2)
# x = np.array_split(a, 3)
# print(x)
# print(y)

# a=np.array([10,20,30,40,50])
# m=a>20
# print(a[m])
# print(a[a%2==0])
# print(a[[2,4]])

# print(np.random.seed(0))
# print(np.random.rand(2,3))
# print(np.random.randint(1,10,5))

# fruits=['Apple', 'Banana', 'Mango', 'Orange']
# print(np.random.choice(fruits,size=2))

# a=np.array([10,20,30,40,50])
# np.random.shuffle(a)
# print(a)


# a=np.array([10,20,30,40,50])
# b=np.where(a>25,'high','low')
# print(b)
# c=np.where(a%2==0, a*2, a*3)
# print(c)

# a=np.array([-2.7, -1.2, 0.3, 2.6])
# print(np.ceil(a))
# print(np.floor(a))
# print(np.round(a))
# print(np.clip(a))
# print(np.abs(a))
# print(np.sign(a))
# print(np.mod(10,3))
# print(np.remainder(10,3))
# print(np.logspace(0,1,10))
# print(np.linspace(0,1,5))

a=np.array([0,1,2,3])
b=np.array([0,1,4,9])
x=np.array([0.5,1.5,2.5])
print(np.interp(x,a,b))