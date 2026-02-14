S1,S2,S3 = (map(int, input().split()))
ds = []
for x in range(1, S1+1):
    for y in range(1, S2+1):
        for e in range(1,S3+1):
              a = x,y,e
              ds.append(a)
tong = []
dem = []
solanxuathien = []
for j in ds:
     tong.append(sum(j))


for k in tong:
     if not k in dem:
          dem.append(k)

sl = 0
s = 0
for p in dem:
    if sl < tong.count(p) and s < p:
        sl = tong.count(p)
        s = p
print(s)