s = str(input().strip())
ds = list(s)

a = "G"
b = "R"
c = "Y"
if s == "":
    print("NO")
elif ds.count(a) == ds.count(b) == ds.count(c):
    print("YES")
else:
    print("NO")