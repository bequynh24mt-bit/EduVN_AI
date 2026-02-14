n = int(input())
x = 2
t = 1
kq = 0
for i in range(n):
    kq = x+t
    x = kq
    t +=2
print(kq)