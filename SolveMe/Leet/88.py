# Input: nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
# Output: [1,2,2,3,5,6]
nums1 = [0]
m=0
nums2=[1]
n=1
last=m+n-1
while m>0 and n>0:
    if nums1[m-1]>nums2[n-1]:
        nums1[last]=nums1[m-1]
        m-=1
    else:
        nums1[last]=nums2[n-1]
        n-=1
    last-=1
while n>0:
    nums1[last]=nums2[n-1]
    n-=1
    last-=1

print(nums1)
# res=[]
# for i in nums1:
#     if i==0:
#         break
#     else:
#         res.append(i)
# for j in nums2:
#     if j==0:
#         break
#     else:
#         res.append(j)
# nums1=res
# print(nums1)