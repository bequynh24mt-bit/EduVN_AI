n = int(input())
a = list(map(int,input().split()))
dem = 0 
for i in range(1,n+1):
    ds = []
    for x in range(i):
        ds.append(a[x])
    cong = 0 
    for l in range(0,i-1):
        ds1 = [ds[l]]
        for r in range(l+1,i):
            ds1.append(ds[r])
            if sum(ds1) == ds[-1]:
                dem+=1
                cong = 1
                print(ds1)
                break
        if cong == 1:
            break
print(dem)
