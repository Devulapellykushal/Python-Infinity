# nums = [3,2,2,3], val = 3
nums=[0,1,2,2,3,0,4,2]
val=2
for v in nums:
    if v==val:
        nums.remove(v)
        nums.append(v)
# print(nums)
count=0
for i in nums:
    if i==val:
        continue
    else:
        count+=1
print(count)