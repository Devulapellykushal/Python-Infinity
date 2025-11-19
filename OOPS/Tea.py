#Emp.py<---File Name and Module Name
class Teacher:
    def readteacherdata(self):
        print('-'*50)
        self.tno=int(input("\tEnter Teacher Number:"))
        self.tname=input("\tEnter Teacher Name:")
        self.subject=float(input("\tEnter Teacher Salary:"))
        self.exp=int(input("\tEnter the Experience of the teacher:"))