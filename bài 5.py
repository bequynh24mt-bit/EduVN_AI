a = list(map(int,input().split()))
ds1 = []
for i in range(0,len(a)-1):
    ds = [a[i]]
    for j in range(i+1,len(a)):
        if a[j] > ds[-1]:
            ds.append(a[j])
        else:
            break
    ds1.append(len(ds))

print(max(ds1))