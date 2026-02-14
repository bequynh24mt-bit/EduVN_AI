import math
a,b,c = map(float,input().split())
if a == 0:
    print(-(c/b))
else:
    X = b**2 -4*a*c
    if X < 0:
        print("Phuong trinh vo nghiem")
    elif X == 0:
        print(f"Phuong trinh co nghiem kep:x= {-(b/(2*a)):.2f}")
    else:
        x1 = -((b+int(math.sqrt(X)))/2*a)
        x2 = -((b-int(math.sqrt(X)))/2*a)
        print(f"x1 = {x1:.2f}, x2 = {x2:.2f}")