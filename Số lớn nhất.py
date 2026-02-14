s = input()
ds = list(s)
ds1 = ds.copy()
kq = []

while True:
    if not len(ds1) == 0:
        t = ds1.index(max(ds1))
        kq.append(ds1[t])
        ds1 = ds1[t+1:]
    else:
        break
print("".join(kq))