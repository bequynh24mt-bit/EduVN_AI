n, m = map(int,input().split())

a =list(map(int,input().split()))
b =list(map(int,input().split()))
ds = a.copy()
g  = 0
while True:
    g+=1
    for i in range(n):
        a[i] =(a[i]+b[i])%m
    if ds == a:
        print(g)
        break

