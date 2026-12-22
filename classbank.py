# from datetime import dt
class bank:
    def __init__(self):
        print("1 IS SAVING ACCOUNT")
        print("2 IS CURRENT ACCOUNT")

        self.n=int(input("Enter your choice : "))    
        if self.n==1:
            self.a=20000
            print(self.a)
        else:
            self.a=30000
            print(self.a)   

        self.passw="dhruvi123"
        self.transactions=[]