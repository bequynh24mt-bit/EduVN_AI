s = str(input())
ds = [i for i in range(0,10)]
kq = 0
for i in ds:
    if kq < s.count(str(i)):
        kq = i
print(kq)