class first:
    def __init__(self):
        self.n=int(input("Enter n :"))

    def logic(self):
        self.fac=1
        self.r=[]
        for i in range(1,self.n+1):
            self.fac=i*self.fac
            self.r+=[self.fac]

    def disp(self):
        print(self.r)

f=first()
f.logic()
f.disp()