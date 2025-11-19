# 30. Write a Python program to get the frequency of the elements in a list
# l=[int(val) for val in input("Enter values in list:").split()]
l=[10,10,10,20,30,20,20,20,20,30]
c=[]
l.sort()
print(l)
for i in l:
    print(i,'--->',l.count(i))





