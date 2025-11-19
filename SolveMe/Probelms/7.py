# Write a Python program to remove duplicates from a list.
l=[1,1,2,2,3,3,4,5,6]
d=[]
for i in l:
    if i in d:
        continue
    else:
        d.append(i)
print(d)

