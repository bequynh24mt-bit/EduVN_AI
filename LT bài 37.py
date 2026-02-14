n = str(input())
k = len(n)
t = 0
for i in n:
    t+=int(i)**k

if t == int(n):
    print("YES")
else:
    print("NO")