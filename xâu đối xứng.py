def doi_xung(s):
    ds = list(s)
    for i in range(len(ds)//2):
        if ds[i] != ds[-i-1]:
            return False
    return True

s = str(input())
ds = list(s)
max = 0

for i in range(len(ds)):
    for j in range(i+1, len(ds)+1):
        x = s[i:j]
        if doi_xung(x):
            if len(x) > max:
                max = len(x)

print(max)  