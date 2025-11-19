#Program for Demonstrating Need of Static Method
#StaticMethodEx6.py
class Employee:
    def readempdata(self):
        self.eno=int(input("Enter Employee Number:"))
        self.ename=input("Enter Employee Name:")
        self.sal=float(input("Enter Employee Salary:"))
        Hyd.objval(self,"Employee")
class Student:
    def readstudata(self):
        self.sno=int(input("Enter Student Number:"))
        self.sname=input("Enter the Student Name:")
        Hyd.objval(self,"Student")
class Teacher:
    def readteacherdata(self):
        self.tno=int(input("Enter Teacher Number:"))
        self.tname=input("Enter Teacher Name:")
        self.tsal=float(input("Enter Teacher salary:"))
        Hyd.objval(self,"Teacher")
class Hyd:
    @staticmethod
    def objval(obj,objinfo):
        print("{} Information".format(objinfo))
        for k, v in obj.__dict__.items():
            print("\t{}--->{}".format(k, v))
eo=Employee()
so=Student()
to=Teacher()
#reading diff values
eo.readempdata()
so.readstudata()
to.readteacherdata()
