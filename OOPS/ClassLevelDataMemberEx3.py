#Program for Storing Student Deatils who are leaning PYTHON Course
# ClassLevelDataMemberEx3.py
class Student():
    course="Python"
# main program
s1=Student()
s2=Student()
#Place Instance Data members in S1 Object
s1.sno=45
s1.sname="kushal"
s1.marks=45.3
#Place Instance Data members in S2 Object
s2.sno=23
s2.sname="sunny"
s2.marks=23.76
#Display S1 object Data (Instance Data members)
print("First Student Number=",s1.sno)
print("First Student Name=",s1.sname)
print("First Student Marks=",s1.marks)
print("First Student Course=",s1.course)
print("--------------------------------------")
#Display S1 object Data (Instance Data members)
print("Second Student Number=",s2.sno)
print("Second Student Name=",s2.sname)
print("Second Student Marks=",s2.marks)
print("Second Student Course=",s2.course)
print("--------------------------------------")



