# 33. Write a Python program to generate all sublists of a list.
# l=[int(val) for val in input("Enter values in list:").split()]
# l=[10,20,30,40,50]
# n = len(l)
#
# k=2
# b=[]
# for i in range(n):
#     for j in range(i+1,n+1):
#         b.append(l[i:j])
# print(b)
# print([l[i:j] for i in range(n) for j in range(i+1,n+1)])
# l=[l[i:j] for i in range(len(l)) for j in range(i+1,len(l)+1)]
# print(l)
# print("List Comprehension")
# l1=[int(v) for v in input().split()]
# l2=[int(v) for v in input().split()]
# print("Zip Function")
# for i,j in zip(l1,l2):
#     print(i,"----",j)
# print("Enumerate Function")
# for i,j in enumerate(l1):
#     print(i,j)
d=dict()
d1={1:2,"kushal":2}
print(d1)
print(d1.get(1))
print(d1.get('kushal'))
print(d1.items())
print(d1.values())
print(d1.keys())
print(d)
print(d1["kushal"])
print(d1['kushal'])
print(d1.get("kushal"))
print(d1.get("5"))
print(d1.get(5))
print(d1.get(1))
print(d1[1])
print(d1.get(12))
