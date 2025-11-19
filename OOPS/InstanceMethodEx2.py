class Student:
    def readstuddata(self,objinfo):   #self---->positional format parameter
        print("-"*50)
        print("Enter the {} Object Information".format(objinfo))
        print("-"*50)
        self.sno=int(input("Enter Student no:"))
        self.name=(input("Enter Student Name:"))
        self.marks=float(input("Enter Student Marks:"))
        print("-------------------------------------------")
        self.dispstuddata(objinfo)  # calling Instance Method by using self.
    def dispstuddata(self,objinfo):
        print("{} Object Information".format(objinfo))
        print("\tStudent Number:{}".format(self.sno))
        print("\tStudent Name:{}".format(self.name))
        print("\tStudent Marks:{}".format(self.marks))
        print("-------------------------------------------")


# print("id of {} in method".format(self,id(self)))

#main program
#create an object of student
s1=Student()
s2=Student()
print("-" * 50)
print("content of s1=",s1.__dict__)
print("content of s2=",s2.__dict__)

#read instance data for s1
# print("id of s1 in instance class",id(s1))
# print("id of s2 in instance class",id(s2))
# print("-" * 50)
s1.readstuddata("First")
s2.readstuddata("Second")

