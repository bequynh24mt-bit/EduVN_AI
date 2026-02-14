n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
a.sort(reverse=False)
b.sort(reverse=True)
kq = 0
for i in range(0,n):
    kq += a[i]*b[i]
print(kq)