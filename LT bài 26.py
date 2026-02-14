n = int(input())
ds = list(map(int,input().split()))
skt = 0
max_a = ds[0]
for i in range(n):
    t = 0
    for j in str(ds[i]):
        t+=int(j)
    if max_a < ds[i] and t >= skt:
        max_a = ds[i]
        skt = t
print(max_a)