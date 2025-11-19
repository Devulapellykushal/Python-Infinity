nums = [1,4,3,3,2]
# Output: 2
l=[]
for i in range(0,len(nums)):
    for j in range(i,len(nums)):
        l.append(nums[i:j+1])
print(l)
print(len(l))
