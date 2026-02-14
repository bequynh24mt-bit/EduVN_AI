x = int(input())
a = list(map(int,input().split()))
a.sort()
while True:
    i = len(a)//2
    if a[i] == x:
        print(i+1)
        break
    elif a[i] < x:
        a = a[i-2:]
    elif  a[i] > x:
        a = a[:i-2]
    if len(a) == 0:
        print("Kh có x")
        break