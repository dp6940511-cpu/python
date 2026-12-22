import math
class first:
    def __init__(self):
        self.n=int(input("Enter n :"))
        self.nn=self.n

    def logic(self):
        self.r=0
        b=0
        self.aa=0
        while self.n>0:
            t=math.floor(self.n%10)
            b+=1
            self.n=math.floor(self.n/10)
        
        self.a=self.nn

        while self.nn>0:
            d=math.floor(self.nn%10)
            self.r=self.r+math.pow(d,b)
            self.nn=math.floor(self.nn/10)

        if self.r==self.a:
            self.aa="This number is armstrong number"
        else:
            self.aa="This number is not armstrong number"

    def disp(self):
        print(self.aa)

f=first()
f.logic()
f.disp()

# import math
# class first:
#     def __init__(self):
#         self.n=int(input("enter n:"))
    
#     def logic(self):
#         self.p=[]
#         for i in range(1,self.n):
#             sum=0
#             t=i
#             while t>0:
#                 r=math.floor(t%10)
#                 sum=sum+(r*r*r)
#                 t=t/10
#             if sum==i:
#                 self.p+=[i]
    
#     def disp(self):
#         print(self.p)

# f=first()
# f.logic()
# f.disp()