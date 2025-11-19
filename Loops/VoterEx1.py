# program for deciding whether the citizen is eligible to vote or not
age=int(input("Enter the AGE of citizen:"))
if age>=18:
    print("{} years age citizen is eligible to vote".format(age))
else:
    print("{} years age citizen is not eligible to vote".format(age))
