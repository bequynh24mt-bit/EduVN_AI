m, n = map(int, input().split())
a = list(map(int, input().split()))
ds1tong = []
for i in range(0, len(a)-n+1):
    t = []
    for j in range(i,i+n):
        t.append(a[j])
    ds1tong.append(t)
ds2tong = []

for i in range(0,len(ds1tong)):
   ds2tong.append(sum(ds1tong[i]))

s = ds2tong.index(max(ds2tong))
t = ds1tong[s]
kq = ""
for i in t:
    kq = kq + str(i)
    kq = kq + " "

print(kq)