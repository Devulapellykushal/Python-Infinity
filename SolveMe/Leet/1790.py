s1='abcd'
s2='dcba'

# If already equal, return True
if s1 == s2:
    print(True)
# print(zip(s1,s2))
# Find indices where s1 and s2 differ
diff = [(c1, c2) for c1, c2 in zip(s1, s2) if c1 != c2]

# Check if exactly two differences and swapping fixes it
print(len(diff) == 2 and diff[0] == diff[1][::-1])
