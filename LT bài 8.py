h,m,s = map(int,input().split())
if (0 <= h <= 23) and (0<= m <= 59) and (0 <= s <= 59):
    print("YES")
else:
    print("NO")