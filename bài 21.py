n = int(input())
a = list(map(int,input().split()))

ucln = sum(a)
if ucln % n != 0 or sum(a) == 0:
    print("Khong can di chuyen lan nao")
else:
    ucln = int(ucln/n)
    t = 0
    for i in a:
        if i > ucln:
            t+=i-ucln

    print(t)