n = int(input())
a = list(map(int, input().split()))

ans = 0

for i in range(n):
    L = i
    while L - 1 >= 0 and a[L - 1] <= a[i]:
        L -= 1

    R = i
    while R + 1 < n and a[R + 1] <= a[i]:
        R += 1

    cnt = 0
    for j in range(L, R + 1):
        if a[j] == a[i]:
            cnt += 1
    if cnt == 1 and (L < i or i < R):
        ans += 1

print(ans)
