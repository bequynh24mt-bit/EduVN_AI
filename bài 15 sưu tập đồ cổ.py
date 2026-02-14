n = int(input())
x = []
for i in range(n):
    i = int(input())
    x.append(i)

a = [1]

for i in range(0,n):
    for j in range(0, len(a)):
        a[j] = a[j]+1
    a.append(x[i])
print(max(a))