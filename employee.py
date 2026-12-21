class employee:
    def __init__(self,n,s,b):
        self.n=n
        self.s=s
        self.b=b
    def total(self):
        print("name:",self.n)
        t=self.s+self.b
        tt=t*12
        print("total salary:",tt)
e=employee("anu",20000,1000)
e.total()