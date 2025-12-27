class udstring():
    def __init__(self):
        self.str1=" "
    def getstr(self):
        self.str1=input("enter string: ")
    def printstr(self):
        print("Result is : ", self.str1.upper())


obj1=udstring()

obj1.getstr()
obj1.printstr()

obj2=udstring()

obj2.getstr()
obj2.printstr()

