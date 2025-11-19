nums = [2, 2, 1]

d = {}

for i in nums:
    d[i] = d.get(i, 0) + 1

for i in nums:
    if d[i] == 1:
        print(i)
        break
