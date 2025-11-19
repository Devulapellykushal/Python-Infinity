# 22. Write a Python program to find the index of an item in a specified list.
l=[1,2,3,4,"kushal"]
x=(int(input("Enter the element in the list:")))
if x not in l:
    print("The Element is not present in the given list")
elif x in l:
    print(l.index(x))