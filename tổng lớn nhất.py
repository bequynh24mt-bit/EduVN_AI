n = int(input())
a = list(map(int,input().split()))
ds = []
for i in range(1,n):
    for j in range(1,n):
        for k in range(1,n):
            if 1 <= i < j < k <= n:
                t = 3*a[i] + 2*a[j] + 5*a[k]
                ds.append(t)

print(max(ds))