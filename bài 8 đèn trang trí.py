n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

a1 = a.copy()
g = 0
while True:
    g += 1
    for i in range(n):
        a1[i] = (a1[i] + b[i]) % m
    if a1 == a:
        break

print(g)
