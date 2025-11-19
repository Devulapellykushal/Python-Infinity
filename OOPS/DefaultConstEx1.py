# program for demonstrating default constructor
class Test:
    def __init__(self):
        print("I am default constructor")
        self.a=1
        self.b=2
        print("val of a ={}".format(self.a))
        print("val of b ={}".format(self.b))
# main program
t1=Test()
t2=Test()