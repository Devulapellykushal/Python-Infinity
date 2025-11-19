# 64. Write a Python program to iterate over two lists simultaneously.
l1=[val for val in input("Enter elements in list 1").split()]
l2=[val for val in input("Enter elements in list 2").split()]
for i,j in zip(l1,l2):
    print(i,j)