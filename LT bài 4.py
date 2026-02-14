def snt(x):
    if x < 2:
        return "No"
    elif x == 2 or x ==3 or x ==5:
        return "Yes"
    elif x % 2 ==0 or x % 3 == 0 or x % 5 == 0:
        return "No"
    else:
        k = 11
        while k*k <= x:
            if x % k == 0 or x % (k+2) == 0:
                return "No"
            k+=6
        return "Yes"
n = int(input())
a = list(map(int,input().split()))
for i in a:
    if i == max(a):
        a.remove(i)
print(max(a))
print(snt(max(a)))