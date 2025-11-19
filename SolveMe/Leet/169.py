# Example
# 1:
#
# Input: nums = [3, 2, 3]
# Output: 3
# Example
# 2:
#
# Input: nums = [2, 2, 1, 1, 1, 2, 2]
# Output: 2
# nums=[2, 2, 1, 1, 1, 2, 2]
# s=len(nums)//2
# r=[]
# for i in nums:
#     if nums.count(i)>s:
#         r.append(i)
# print(max(r))
nums =[2,2,3,1,2,3,1,6]
nums.sort()
print(nums[len(nums)//2])