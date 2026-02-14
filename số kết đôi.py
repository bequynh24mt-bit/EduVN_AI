n = int(input())
ans = 0

for i in range(1,n+1):
    if n % i == 0:
        if (i* (n//i) == n) and (i/(n//i) >= 1/2):
            ans = 1
            break
print(ans)