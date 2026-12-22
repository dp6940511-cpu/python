# class first:
#     def __init__(self):
#         self.n=int(input("Enter n :"))

#     def logic(self):
#         self.nn=1
#         self.r=[]
#         while self.nn<=self.n:
#             self.t=self.nn
#             sum=0
#             i=1

#             while i<self.t:
#                 if self.t%i==0:
#                     sum+=i
#                 i+=1
            
#             if sum==self.nn:
#                 self.r+=[self.nn]
#             self.nn+=1

#     def disp(self):
#         print(self.r)
    
# f=first()
# f.logic()
# f.disp()


class first:
    def __init__(self):
        self.n=int(input("Enter n :"))

    def logic(self):
        self.nn=1
        self.r=[]
        while self.nn<=self.n:
            self.t=self.nn
            sum=0
            i=1

            while i<self.t:
                if self.t%i==0:
                    sum+=i
                i+=1
            
            if sum==self.nn:
                self.r="This number is perfect number"
            else:
                self.r="This number is not perfect number"
            self.nn+=1

    def disp(self):
        print(self.r)
    
f=first()
f.logic()
f.disp()