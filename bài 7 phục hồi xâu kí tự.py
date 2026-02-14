s = str(input().strip())
s = s.lower()
n = int(input())
ds = []
for i in range(n):
    i = str(input())
    ds.append(i)

ds1 = []  
for w in ds:
    w = w.replace(" ", "") 
    w = w.lower()         
    ds1.append(w)            

s2 = 0
for i in ds1:
    dd = 0
    for j in i:
        if j in s:
            dd += 1
    if dd == len(s): 
        print(ds[s2])
        break
    s2 += 1
