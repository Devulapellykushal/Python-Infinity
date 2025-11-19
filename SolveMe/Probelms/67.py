# 67. Write a Python program to find all the values in a list are greater than a specified number.
l=[int(val) for val in input("Enter the list items:").split()]
a=int(input("Enter the value to be compared:"))
op=[]
for i in l:
    if i>a:
        op.append(i)
    else:
        print("There are no items greater than the value {}".format(a))
print(op)
