n = input()
ds = []
for i in range(0,len(n)-1):
    # print((n[i]),(n[i+1]))
    if (int(n[i]) % 2 == 1 and int(n[i+1]) % 2 == 0) or (int(n[i]) % 2 == 0 and int(n[i+1]) % 2 == 1):
        ds.append("YES")
    else:
        ds.append("NO")
        break

if "NO" in ds:
    print("NO")
else:
    print("YES")