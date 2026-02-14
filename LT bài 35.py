n = int(input())
ds = list(map(float,input().split()))
t = 0
for i in ds:
    t+=i
print(f"{t:.2f}")