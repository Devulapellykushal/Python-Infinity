# Input: digits = [1,2,3]
# Output: [1,2,4]
# Explanation: The array represents the integer 123.
# Incrementing by one gives 123 + 1 = 124.
# Thus, the result should be [1,2,4]

a="1106"
b="19"
carry=0
res=""
a=list(a)
b=list(b)

while a or b or carry:
    if a:
        carry+=int(a.pop())
    if b:
        carry+=int(b.pop())
    res += str(carry % 2)
    carry //= 2

print(res[::-1])