def snt(n):
    if n < 2 or n % 2 == 0 or n % 3 == 0 or n % 5 == 0:
        return False
    elif n == 2 or n == 3 or n == 5:
        return True
    else:
        k = 5
        while k*k <= n:
            if n % k == 0 or n % (k+2) == 0:
                return False
            k+=6
        return True
n = int(input())
if snt(n):
    print("YES")
else:
    print("NO")