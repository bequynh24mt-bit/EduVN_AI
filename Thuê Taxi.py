n = int(input())
l = 0
if n % 3 == 0:
    print(0,n//3)
else:
    while True:
        if n % 3 == 0:
            break
        n-=2
        l+=1
    print(l,n//3)