a = []
for _ in range(3):
    x,y = map(int,input().split())
    a.append(x)
    a.append(y)
x = 0 
y = 0
for i in a:
    if a.count(i) == 1:
        if x == 0:
            x = i 
            a.append(i)
        else:
            y = i
            a.append(i)
print(x,y)