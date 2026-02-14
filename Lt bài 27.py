n = str(input())
t = 0
for i in range(0,len(n)):
    if i % 2 == 0:
        t+=int(n[i])
    else:
        t-=int(n[i])
print(t)
