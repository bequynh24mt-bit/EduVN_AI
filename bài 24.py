def snt(x):
    if x < 2:
        return False
    if x == 2 or x == 3 or x == 5:
        return True
    if x % 2 == 0 or x % 3 == 0 or x % 5 == 0:
        return False

    k = 5
    while k * k <= x:
        if x % k == 0 or x % (k + 2) == 0:
            return False
        k += 6
    return True
n = int(input())
ds = []
for i in range(n):
    i = int(input())
    ds.append(i)

for i in ds:
    t = 0
    for j in range(2, i+1):
        if snt(j):
            if snt(i-j):
                print(j, i-j)
                t = 2
                break
    if t== 0:
        print("khong")
        