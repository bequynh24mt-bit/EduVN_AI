x = str(input().strip())

s1 = []
ds = []
k = True

for i in range(len(x)):
    j = x[i]
    if j == '(':
        s1.append(i)
    elif j == ')':
        if not s1:
            k = False
            break
        s = s1.pop()
        ds.append(x[s:i+1])

if s1:
    k = False

if not k:
    print(-1)
else:
    print(len(ds))
    for c in ds:
        print(c)
