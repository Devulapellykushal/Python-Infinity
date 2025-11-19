timePoints = ["23:59","00:00"]
min=sorted(int(h)*60 + int(m) for h,m in (t.split(':') for t in timePoints))
print(min)
