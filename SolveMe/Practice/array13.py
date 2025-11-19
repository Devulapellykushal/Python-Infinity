# Input: arr[] = [2, 3, -8, 7, -1, 2, 3]
# Output: 11
# Explanation: The subarray {7, -1, 2, 3} has the largest sum 11.
a= [2, 3, -8, 7, -1, 2, 3]
r=[]
for i in range(0,len(a)):
   r.append(a[i:i+1])
print(r)