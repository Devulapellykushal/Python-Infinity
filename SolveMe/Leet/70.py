n=int(input())
def r(n):
    if n==1 or n==0:
        return 1
    return r(n-1)+r(n-2)
ans = r(n)
print(ans)
