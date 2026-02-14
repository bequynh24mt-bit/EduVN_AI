n = int(input())
kq = 0
for i in range(100,n+1):
    k = len(str(i))
    t = 0
    for x in str(i):
        t+=int(x)**k
    if t == i:
        kq+=1
print(kq)