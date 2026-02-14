import math
n = int(input())

def so_chinh_phuong(x):
    if x < 1:
        return False
    else:
        s = int(math.isqrt(x))
        return s*s == x
if n == 1:
    print(1)
else:
    ans = 0
    for i in range(1,int(math.sqrt(n))+1):
        if n % i == 0:
            if not so_chinh_phuong(i):
                ans = max(ans,i)
            if not so_chinh_phuong(n//i):
                ans = max(ans,n//i)
    print(ans)