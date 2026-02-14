n = int(input())
a = list(map(int, input().split()))
x = 0

while a:
    if a[0] == 6:
        x += 1
        for i in range(1):
            a.pop(0)
    elif len(a) >= 2:
        s = a[0] + a[1]
        if s == 6:
            x += 1
            for i in range(2):
                a.pop(0)
        else:
            x += 1
            a.append(s - 6)
            for i in range(2):
                a.pop(0)
    else:
        x += 1
        for i in range(1):
            a.pop(0)

print(x)
