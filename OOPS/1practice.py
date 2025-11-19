class Employee:
    def readempdata(self):
        self.empno=int(input("Enter Employee Number:"))
        self.empname=input("Enter Employee Name:")
        self.sal=float(input(("Enter employee Sal:")))

class Student:
    def readstudata(self):
        self.stuno = int(input("Enter Student Number:"))
        self.stuname = input("Enter Student Name:")
        self.marks = float(input("Enter Student Marks:"))

class Teacher:
    def readteadata(self):
        self.teaname = input("Enter Teacher Name:")
        self.sal = float(input(("Enter Teacher Sal:")))

class Hyd:
    @staticmethod
    def dispobjinfo(obj,objinfo):
        print("*"*50)
        print("{} Information".format(objinfo))
        print("*"*50)
        for k,v in obj.__dict__.items():
            print("\t{}--->{}".format(k,v))
        print("*" * 50)


e1=Employee()
s1=Student()
t1=Teacher()
h1=Hyd()
e1.readempdata()
s1.readstudata()
t1.readteadata()
#Display the Data of Different Objects of Different Classes
#By using Single Method called Static Method
Hyd.dispobjinfo(e1,"Employee") # calling static method by using Class Name
Hyd.dispobjinfo(s1,"Student") # calling static method by using Class Name
Hyd.dispobjinfo(t1,"Teacher") # calling static method by using Class Name
Hyd().dispobjinfo(t1,"Teacher")

