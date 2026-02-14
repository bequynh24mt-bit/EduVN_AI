n = int(input())
ds= list(map(int,input().split()))
t = 0
for i in ds:
    if i % 2 == 0:
        t+=i
print(t)