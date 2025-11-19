# prog for demon parameterised const
class Test:
    def __init__(self,a,b):
        print("I am default constructor")
        self.a=a
        self.b=b
        print("val of a ={}".format(self.a))
        print("val of b ={}".format(self.b))
# main program
t1=Test(10,20)
t2=Test(100,200)