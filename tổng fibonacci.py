n = int(input())
ds = [0,1]
for i in range(n-1):
    if ds[i]+ds[i+1] > n:
        break
    ds.append(ds[i]+ds[i+1])

if not n in ds:
    print(n)
else:
    for i in ds:
        for j in ds:
            if i+j == n:
                print(max(i,j),min(i,j))
                break
        if i+j == n:
            break

