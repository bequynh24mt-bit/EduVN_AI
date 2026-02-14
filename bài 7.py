s = input()
s =s.lower()
ds = []
ds1 = []
n = int(input())
for i in range(3):
    i = str(input())
    ds.append(i)
    ds1.append(i)

for i in range(0,n):
    t = ds[i]
    t = t.lower()
    t = t.replace(" ", "")
    ds[i] = t
vitri = 0
for i in ds:
    t = 0
    for j in range(0, len(s)):
        if i[j] in s:
            t+=1
        else:
            break
    if t == len(s):
        print("KQ:")
        print(ds1[vitri])
        break
    vitri+=1
