a,b = map(int,input().split())
t = 0
for i in range(a,b+1):
    for j in range(1,i+1):
        if i // j == i % j:
            t+=1
print(t)