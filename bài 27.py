n = input()
while True:
    ds = []
    t = 0
    n = str(n)
    for j in n:
        ds.append(j)
    for j in ds:
        if ds.count(j) >1:
            break
        t+=1
    if t == len(ds):
        print(n)
        break
    else:
        n = int(n)
        n+=1