# program for deciding whether the citizen is eligible to vote or not
while True:
    age=int(input("Enter the Age:"))
    if age>=18 and age<=100:
        print("{} is Valid Age to Vote".format(age))
        break
    else:
        print("\t{} Invalid Age--try Again".format(age))
