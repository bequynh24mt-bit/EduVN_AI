n = int(input())
ds = list(map(int,input().split()))
ds_d = []
ds_a  = []
for i in ds:
    if i > 0 and not i in ds_d:
        ds_d.append(i)
    if i < 0 and not i in ds_a:
        ds_a.append(i)

kq = 0
skt = 0
for i in ds_d:
    if ds.count(i) >= skt or i > kq:
        kq = i
        skt = ds.count(i)
print(kq,skt)
kq = 0
skt = 0
for i in ds_a:
    if ds.count(i) >= skt and i < kq:
        kq = i
        skt = ds.count(i)
print(kq,skt)



