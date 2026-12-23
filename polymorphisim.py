# l=[10,20,30,40]
# print(len(l))
# s="Welcome"
# print(len(s))
class Ws:
    def displayinfo(self):
        print("welcome to Wscubetech")

class IIp(Ws):
    def displayinfo(self):
        super().displayinfo()
        print("Welcome to IIP")        

obj=IIp()
obj.displayinfo()





