nums = [1,2,3,4]
k = 5
start=0
end=len(nums)-1
count=0
while start<=end:
    if nums[start]+nums[end]==k:
        nums.remove(start)
        nums.remove(end)
        count+=1
        end-=1
        print(count)
