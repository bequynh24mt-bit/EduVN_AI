n,k = map(int,input().split())
a = []
for i in range(n):
    i = list(map(int,input().split()))
    a.append(i)
ds = []
for i in range(n):
    ds.append(a[i][0])
x0 = min(ds)

ds = []
for i in range(n):
    ds.append(a[i][1])
x1 = max(ds)

ds = []
for i in range(n):
    ds.append(a[i][2])
y0 = max(ds)


ds = []
for i in range(n):
    ds.append(a[i][3])
y1 = min(ds)

print(x0-k, x1+k, y0+k, y1-k)