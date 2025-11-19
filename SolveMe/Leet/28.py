haystack = "leetcode"
needle = "code"
s=[]
if needle not in haystack:
    print(-1)
else:
    for i in range(len(needle)):
         if haystack[i]==needle[i]:
                s.append(i)
    print(s)