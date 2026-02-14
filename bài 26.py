n, q = map(int,input().split())
a = list(map(int,input().split()))
ds = []
for i in range(q):
    i = list(map(int, input().split()))
    ds.append(i)

for i in ds:
    ds1 = []
    a1 = i[0]
    b1 = i[1]
    for j in range(a1, b1+1):
        ds1.append(a[j])
    print(max(ds1))