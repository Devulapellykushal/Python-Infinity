#StudentMarksReportEx1.py
#validation of student number
while True:
    num=int(input("Enter Student Number:"))
    if num>0 :
        break
    else:
        print("\t{} is Invalid Student Number".format(num))
#Validation of name
while True:
    name=input("Enter Name:")
    l=name.strip()
    if len(l)==0:
        print("Invalid Input")
    else:
        res="Valid"
        for word in l:
            if not word.isalpha():
                res="Invalid"
                break
        if res=="Invalid":
            print("{} is Invalid".format(name))
        elif res=="Valid":
            # print("{} is valid".format(name))
            break
# validation of cmarks
while True:
    cm=int(input("Enter Marks of cm:"))
    if cm<0 or cm>100:
        print("{} is Invalid Input".format(cm))
    else:
        break
# validation of cppmarks
while True:
    cppm = int(input("Enter Marks of cppm:"))
    if cppm < 0 or cppm > 100:
        print("{} is Invalid Input".format(cppm))
    else:
        break
# validation of pymarks
while True:
    py = int(input("Enter Marks of py:"))
    if py < 0 or py > 100:
        print("{} is Invalid Input".format(py))
    else:
        break
# cal total marks
totmarks=cm+cppm+py
print("Total Marks are {}".format(totmarks))
percentage=round(totmarks/300*100,2)
print("Percentage is {}".format(percentage))


if cm<40 or cppm<40 or py<40:
    grade="FAIL"
else:
# if totmarks ranges between 250 and 300 then give grade="DISTINCTION"
    if totmarks<=300 and totmarks>=250:
        grade="DISTINCTION"
    elif (250 > totmarks >= 200):
        grade = "FIRST"
    elif (totmarks in range(150, 200)):
        grade = "SECOND"
    elif (totmarks in range(120, 150)):
        grade = "THIRD"
# Display the Student Marks Report
print("="*50)
print("\t\tSTUDENT MARKS REPORT")
print("="*50)
print("\t\tStudent Number:{}".format(num))
print("\t\tStudent Name:{}".format(name))
print("\t\tStudent Marks in C:{}".format(cm))
print("\t\tStudent Marks in C++:{}".format(cppm))
print("\t\tStudent Marks in Py:{}".format(py))
print("-"*50)
print("\t\tStudent Total Marks :{}".format(totmarks))
print("\t\tStudent Percentage of Marks :{}".format(percentage))
print("\t\tStudent Grade :{}".format(grade))
print("="*50)