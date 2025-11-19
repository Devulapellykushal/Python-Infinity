# Example 1:
#
# Input: s = "abc", t = "ahbgdc"
# Output: true
# Example 2:
#
# Input: s = "axc", t = "ahbgdc"
# Output: false
s = "abc"
t = "ahbgdc"
i=0
j=0
while(i<len(s)):
        if s[i] == t[j]:
            i+=1
            j+=1
        else:
            j+=1
