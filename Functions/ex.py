nums = [1,8,2,3]
       # [0  1  2   3]
target = 9
x=len(nums)
# two pointer approach
i=0
j=len(nums)-1
sum=0
while(i<j):
    sum=nums[i]+nums[j]
    if sum==target:
        print(i,j)
        break
    elif sum<target:
        i=i+1
    else:
        j=j-1



