m,n = map(int,input().split())
ds = []
for i in range(m):
    i = list(map(int,input().split()))
    ds.append(i)
kq1 = []
for i in range(m):
    for j in range(n):
        ds1 = ds[i][j]
        if i-1 >= 0 and ds1 > ds[i-1][j]:
            continue
        if j-1 >= 0 and ds1 > ds[i][j-1]:
            continue
        if i-1 >= 0 and j-1 >= 0 and ds1 > ds[i-1][j-1]:
            continue
        if i+1 < m and ds1 > ds[i+1][j]:
            continue
        if j+1 < n and ds1 > ds[i][j+1]:
            continue
        if i+1 > m and j+1 > n and ds1 > ds[i+1][j+1]:
            continue
        kq = f"{i+1} {j+1}"
        kq1.append(kq)

print(len(kq1))

for i in kq1:
    print(i)