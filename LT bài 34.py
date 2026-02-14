n = int(input())
ds = list(map(int,input().split()))
t = [str(ds[i]) for i in range(0,n)]
print(" ".join(t))