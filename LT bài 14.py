a,b = map(float,input().split())
if a == 0 and b == 0:
    print("VO SO NGHIEM")
elif a == 0:
    print("VO NGHIEM")
else:
    b = -b
    print(b/a)