a,b = map(int,input().split())
t = 0
for i in range(a,b+1):
    if i % 6 == 0:
        t+=i

print(t)