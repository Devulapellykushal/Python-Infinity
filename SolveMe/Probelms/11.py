# 11. Write a Python function that takes two lists and returns True if they have at least one common member.
l=[1,2,3,4,5]
u=[1,9,8,7,6,0]

# method 1
# for i in l:
    # for j in u:
    #     if i==j:
    #         print(True)
    #     else:
    #         continue

# method 2
# s=set(l).intersection(set(u))
# if len(s)>0:
#     print(True)
# else:
#     print("No Common Elements")

# method function
def comele():
    s = set(l).intersection(set(u))
    if len(s) > 0:
        print(True)
    else:
        print("No Common Elements")
comele()







