
# Output: "leetcode"
# Explanation: As shown, "codeleet" becomes "leetcode" after shuffling.
s = "codeleet"
i = [4,5,6,7,0,2,1,3]
l=list(s)
r=[]
for j in l:
    l[i[j]]=s[j]
print(''.join(l))