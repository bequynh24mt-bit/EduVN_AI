import math
n = float(input())
if not n % 1 == 0:
    print(math.floor(n))
else:
    print(int(n-1))