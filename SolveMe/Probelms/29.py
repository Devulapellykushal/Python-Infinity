# 29. Write a Python program to get unique values from a list.
l=[int(val) for val in input("Enter values in list:").split()]
ll=[]
for i in l:
    if i not in ll:
        ll.append(i)
print(ll)
