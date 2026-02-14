n = int(input())
ds = []
for i in range(1,n//2+1):
    if n % i == 0:
        ds.append(i)
if sum(ds) == n:
    print("YES")
else:
    print("NO")