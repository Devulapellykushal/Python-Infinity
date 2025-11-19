# 1. Write a Python program to sum all the items in a list.
l=[1,2,3,4,5]
s=0
for v in l:
    if type(v)==int or type(v)==float:
        s = s + v

    else:
        print("Cannot sum the list ")
        break
else:
    print("list =",l)
    print("The Sum of all items of list is {}".format(s))