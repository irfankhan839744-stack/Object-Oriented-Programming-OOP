class DemoClass:
    a=10
    def __init__(self):
        print("Welcome to wscubetech")
        
    def showvalue(self):
        # print(self.a)
        self.c=self.a*self.a
        print(self.c)
    def showvalue1(self,a,b):
        # print("Welcome to Wscubetech")
        print(a+b)



obj=DemoClass()
obj.showvalue() 
obj.showvalue1(20,30)