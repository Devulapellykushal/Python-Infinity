l=[17,19,25,9,0,25,-2]
for i in l:
    if i<=0:
        print("*"*50)
        print("{} is Invalid input".format(i))
        continue
    print("*"*50)
    print("Mul table for {} ".format(i))
    print("*"*50)
    for j in range(1,11):
        print("{} x {} ={}".format(i,j,i*j))
print("*"*50)