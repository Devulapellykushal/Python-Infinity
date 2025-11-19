# while loop in for loop
i =1
while(i<=5):
    print("*"*50)
    print("outer loop {}".format(i))
    print("*"*50)
    i=i+1
    for j in range(1,4)[::-1]:
        print("\tInner loop {} in {} ".format(j,i))
    else:
        print("inner loop else part")
else:
    print("outer loop else part")

print("*"*50)