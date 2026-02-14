a = str(input())
ds1 = []
ds2 = []
for i in range(0,len(a)//2):
    ds1.append(a[i])
for i in range(1,len(a)//2+1):
    ds2.append(a[-i])
t = 0
for i in a:
    if (ds1.count(i) == 1 and ds2.count(i) == 0) or (ds1.count(i) == 0 and ds2.count(i) == 1):
        t+=1
print(t+len(a))