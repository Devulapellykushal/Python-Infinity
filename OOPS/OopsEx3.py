# program for calculating factorial of a given number by using classes and objectss

#
# -----------------------------------------------------
#
#
#                         CLASS
#
#
# -----------------------------------------------------
#
#
#                         Save data
#
#
# -----------------------------------------------------
#
#
#                         Get data
#
#
# -----------------------------------------------------
#

class Fact:
    def getval(self):
        self.n=int(input("Enter a Number for cal Factorial:"))
    def calFact(self):
        if self.n<0:
            return ("Factorial for negative number is not possible")
        else:
            fact=1
            for i in range(1,self.n+1):
                fact=fact*i
            return fact
    def dispresult(self):
        print("Factorial({}) is {} ".format(self.n,self.calFact()))
s=Fact()
s.getval()
s.calFact()
s.dispresult()
