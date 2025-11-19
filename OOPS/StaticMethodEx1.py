class Employee:
    def readempdata(self):
        self.eno=int(input("Enter Employee Number:"))
        self.ename=(input("Enter Employee Name:"))
        self.sal=float(input("Enter Employee Salary:"))
class Student:
    def readstudata(self):
        self.sno=int(input("Enter Student Number:"))
        self.sname=(input("Enter Student Name:"))
class Teacher:
    def readteacherdata(self):
        self.tno=int(input("Enter Teacher Number:"))
        self.tname=(input("Enter Teacher Name:"))
        self.subject=(input("Enter Teacher Subject:"))
        self.exp=int(input("Enter Teacher Experience:"))
# display data of different obj of diff classes unsing single method called as static method
# operations on all classes is called static
class Hyd:
    @staticmethod
    def dispobjsinfo(obj,objval):
        print("I am static method")
        print(obj.__dict__,type(objval.__dict__))
#main function
eo=Employee()
so=Student()
to=Teacher()
print(eo.__dict__)
print(so.__dict__)
print(to.__dict__)
eo.readempdata()
so.readstudata()
to.readteacherdata()
print(eo.__dict__)
print(so.__dict__)
print(to.__dict__)
Hyd.dispobjsinfo(eo,"Employee") #calling static method by using class name
Hyd.dispobjsinfo(so,"Student") #calling static method by using class name
Hyd.dispobjsinfo(to,"Teacher") #calling static method by using class name

