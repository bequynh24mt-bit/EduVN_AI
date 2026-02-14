n,k = map(int,input().split())
a = list(map(int,input().split()))
t = 0
for i in range(k):
    max_a = max(a)
    t+=max_a
    a.remove(max_a)
print(t)