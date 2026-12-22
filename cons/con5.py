# import math
# class first:
#     def __init__(self):
#         self.n=int(input("Enter n :"))

#     def logic(self):
#         self.nn=1
#         self.rr=[]
#         while self.nn<=self.n:
#             sum=0
#             self.t=self.nn
            
#             while self.t>0:
#                 r=math.floor(self.t%10)
#                 fact=1
#                 i=1

#                 while i<=r:
#                     fact=fact*i
#                     i+=1
#                 sum+=fact
#                 self.t=math.floor(self.t/10)
#             if sum==self.nn:
#                 self.rr+=[self.nn]
#             self.nn+=1
    
#     def disp(self):
#         print(self.rr)


# f=first()
# f.logic()
# f.disp()


import math
class first:
    def __init__(self):
        self.n=int(input("Enter n :"))

    def logic(self):
        self.nn=1
        self.rr=[]
        while self.nn<=self.n:
            sum=0
            self.t=self.nn
            
            while self.t>0:
                r=math.floor(self.t%10)
                fact=1
                i=1

                while i<=r:
                    fact=fact*i
                    i+=1
                sum+=fact
                self.t=math.floor(self.t/10)
            if sum==self.nn:
                self.rr="This number is strong number"
            else:
                self.rr="This number is not strong number"
            self.nn+=1
    
    def disp(self):
        print(self.rr)


f=first()
f.logic()
f.disp()