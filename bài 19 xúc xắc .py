n1,n2,n3 = map(int, input().split())

ds = {}
for a in range(1, n1+1):
    for b in range(1, n2+1):
        for c in range(1, n3+1):
            t = a+b+c
            ds[t] = ds.get(t, 0) + 1

max1 = max(ds.values())
for k, v in ds.items():
    if v == max1:
        print(k)
        break

