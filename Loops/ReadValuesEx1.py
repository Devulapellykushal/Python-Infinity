# program for reading values from keyboard and display
nov=int(input("How many values do you want to enter:"))
if nov<=0:
    print(" {} is Invalid ".format(nov))
else:
    l=[]
    for i in range(1,nov+1):
        val=input("Enter {} value :".format(i))
        l.append(val)
    else:
        print(l)


