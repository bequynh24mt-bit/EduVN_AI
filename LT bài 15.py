m , y = map(int,input().split())
if m > 12 or m < 1:
    print("THANG KHONG HOP LE")
elif m == 2:
    if y % 4 == 0 or y % 400 == 0 and not y % 100 ==0:
        print(29)
    else:
        print(28)
elif m in (1,3,5,7,8,10,12):
    print(31)
else:
    print(30)