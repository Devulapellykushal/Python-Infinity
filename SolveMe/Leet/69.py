# sqrt without using pow(x,val) and x**2
x=int(input())
# left=0
# right=n
# while left<=right:
#     mid=(left+right)//2
#     if mid*mid==n:
#         print(mid)
#     elif mid*mid<n:
#         left=mid+1
#     else:
#         right=mid-1
# else:
#     print(right)

left = 0
right = x
while left <= right:
    mid = (left + right) // 2
    if mid * mid < x:
        left = mid + 1
    elif mid * mid > x:
        right = mid - 1
    else:
        print(mid)
print(right)
