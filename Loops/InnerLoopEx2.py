# while loop in while loop
i=1
while i<=5:
    print("*"*50)
    print("Value of outerloop:",i)
    print("*"*50)
    j=1
    while(j<=3):
        print("Value of inner loop {} in {} ".format(j,i))
        j=j+1
    else:
        i=i+1
        print("else part of the inner loop")
print("else part of the outerloop")

print("*"*50)