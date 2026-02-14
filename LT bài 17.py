a,b,c = map(float,input().split())

if (a+b) > c and (b+c) > a and (a+c) > b:
    a,b,c = sorted([a,b,c])
    if a == b == c:
        print("Tam giac deu")  
    elif a**2 + b**2 == c**2 and a == b:
        print("Tam giac vuong can")
    elif a**2 + b**2 == c**2:
        print("Tam giac vuong")
    elif a== b or b == c or a == c:
        print("Tam giac can")   
    else:
        print("Tam giac thuong")
else:
    print("Đó không phải tam giác")