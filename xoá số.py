s = input().strip()
ds = []
for i in s:
    if i.isdigit():
        ds.append(int(i))
if len(ds) < 4:
    print("".join(ds))
else:
    kq = []
    start = 0 
    end = 0
    for i in range(4):
        end = len(ds)-(4 - (len(kq)+1))
        max_ds = 0
        vitri = 0
        for j in range(start,end):
            if max_ds < ds[j]:
                max_ds = ds[j]
                start = j+1
        kq.append(str(max_ds))
    print("".join(kq))