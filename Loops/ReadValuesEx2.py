# program for reading values from keyboard and display suing while loop
nov=int(input("How many values do you want to enter:"))
if nov<=0:
    print(" {} is Invalid ".format(nov))
else:
    l=list()#creating an empty list for storing values cmg dynamically from keyboard
    i=1
    while(i<=nov):
        val=input("Enter {} value:".format(i))
        i+=1
        l.append(val)
    else:
        print("Content of list",l)


