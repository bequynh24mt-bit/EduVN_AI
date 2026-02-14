n = int(input())
ds = []
ds1 = []
for i in range(1, int(n/2)+1):
    if n % i == 0:
        ds.append(str(i))
        ds1.append(int(i))
print("Các ước của n: "+", ".join(ds))
if sum(ds1) == n:
    print("n là số hoàn hảo")
else:
    print("n KHÔNG phải là số hoàn hảo")

ds1 = []
kq = []
for i in range(1, n+1):
    for j in range(1, int(i/2)+1):
        if i%j==0:
            ds1.append(j)

    if sum(ds1) == i:
        kq.append(str(i))
    ds1 = []

if len(kq) == 0 :
    print("Không có số hoàn hảo nào trong phạm vi từ 1 đến n")
else:
    print("Từ 1 đến n có các số hoàn hảo đó là: "+", ".join(kq))
    