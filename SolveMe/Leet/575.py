# Input: candyType = [1,1,2,2,3,3]
# Output: 3
# Explanation: Alice can only eat 6 / 2 = 3 candies. Since there are only 3 types, she can eat one of each type.
c= [1,2,2,3,3]
l={}
for i in c:
    l[i]=c.count(i)
print(l)