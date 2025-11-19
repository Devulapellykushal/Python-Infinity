# for loop in while loop
i=1
while(i<=5):
    print("*"*50)
    print("Value of OuterLoop:",i)
    print("*"*50)
    for j in range(1,4):
        print("\tValue of Innerloop {} in {}".format(j,i))
    else:
        i=i+1
        print("else part of inner for loop")
else:
    print("else part of outer while loop")

print("*"*50)

