# Happy Number
n=19
while n == 1 :
    r = n % 10
    n = n // 10
    if (r * r + n * n) == 1:
        print(True)