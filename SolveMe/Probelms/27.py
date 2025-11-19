# 27. Write a Python program to find the second smallest number in a list.
l=[int(val) for val in input("Enter values in list:").split()]
print(l)
l.sort()
print("Second Smallest number of {} is {}".format(l,l[1]))
print("Second Largest number of {} is {}".format(l,l[-2]))

