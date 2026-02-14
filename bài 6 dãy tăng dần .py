def snt(x):
    if x < 2:  
        return False
    if x in (2, 3, 5, 7): 
        return True
    if x % 2 == 0 or x % 3 == 0 or x % 5 == 0 or x % 7 == 0:
        return False
    
    k = 11
    while k * k <= x:
        if x % k == 0 or x % (k + 2) == 0:  
            return False
        k += 6
    return True

n = int(input())
a = list(map(int, input().split()))
tbc = []
for i in a:
    if i > 0:
        tbc.append(i)

print("Câu 1:",float(sum(tbc)/len(tbc)))

snt2 = []
for i in a:
    if snt(i):
        snt2.append(str(i))
print("Câu 2:"," ".join(snt2))
ds = []
for i in range(0,n):
    tam = [a[i]]
    if tam[0] !=0:
        for j in range(i+1,n-1):
            if a[i] == 0 or a[j] == 0:
                ds.append(tam)
                break
            elif a[i] < a[j]:
                tam.append(a[j])
            else:
                ds.append(tam)
                break
dd = []
for i in ds:
    dd.append(len(i))
vt = []
vtcd = 0
max1 = max(dd )
for i in dd:
    if i == max1:
        vt.append(vtcd)
    vtcd+=1

ds1 = []
i1 = 0
for i in ds:
    x = 0
    for j in i:
        x+=1
    if x == max(dd):
        for j in i:
            ds1.append(str(j))
        if len(vt) == 1:
            print("Câu 3:"," ".join(ds1))
        if len(vt) > 1:
            if i1 == 0:
                print("Câu 3:")
                i1 = 1
            print(" ".join(ds1))
            ds1 =[]
