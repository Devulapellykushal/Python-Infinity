# ClassLevelDataMemberEx2.py
#Program for Storing Student Deatils who are leaning PYTHON Course
class Student:
    crs="Python"
#main program
s1=Student()
s2=Student()
#Place Instance Data members in S1 Object
s1.sno=10
s1.sname="RS"
s1.marks=44.4
#Place Instance Data members in S2 Object
s2.sno=30
s2.sname="Rk"
s2.marks=55.3
#Display S1 object Data (Instance Data members)
print("First Student Number=",s1.sno)
print("First Student Name=",s1.sname)
print("First Student Marks=",s1.marks)
print("First Student Course=",Student.crs)
print("--------------------------------------")
#Display S1 object Data (Instance Data members)
print("Second Student Number=",s2.sno)
print("Second Student Name=",s2.sname)
print("Second Student Marks=",s2.marks)
print("Second Student Course=",Student.crs)
print("--------------------------------------")