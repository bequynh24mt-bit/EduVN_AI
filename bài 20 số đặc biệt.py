n = int(input())
ds = []

for i in range(n):
    i = int(input())
    ds.append(i)

kq = 0
for i in ds:
    if ds.count(i) == 1:
        kq = i
print(kq)