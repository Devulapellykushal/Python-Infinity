# program for demonstrating for loop in for loop
# for loop in for loop
for i in range(1,6):
    print("*"*50)
    print("val of outerloop:",i)
    print("*"*50)
    for j in range(1,3):
        print("\tVal of {} in {} outerloop".format(j,i))
    else:
        print("else part of inner loop")
else:
    print("else part of outer loop")
print("*"*50)