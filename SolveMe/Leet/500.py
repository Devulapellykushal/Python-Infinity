# # Input: words = ["Hello","Alaska","Dad","Peace"]
# #
# # Output: ["Alaska","Dad"]
# #
# the first row consists of the characters "qwertyuiop",
# the second row consists of the characters "asdfghjkl", and
# the third row consists of the characters "zxcvbnm".
a="qwertyuiop"
set1 = {'q', 'w', 'e', 'r', 't', 'y', 'u', 'i', 'o', 'p'}
set2 = {'a', 's', 'd', 'f', 'g', 'h', 'j', 'k', 'l'}
set3 = {'z', 'x', 'c', 'v', 'b', 'n', 'm'}
words = ["Hello","Alaska","Dad","Peace"]
res = []
for i in words:
    w=set(i.lower())
    if w&set1==w or w&set2==w or w&set3==w:
        res.append(i)
print(res)
