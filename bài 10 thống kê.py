n = int(input())
a = list(map(int,input().split()))
ds = []
for i in a:
    if not i in ds:
        ds.append(i)
ds.sort()
for i in ds:
    print(f"{i} {a.count(i)}")