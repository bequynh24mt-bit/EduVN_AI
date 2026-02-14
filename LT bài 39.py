n = int(input())
a = list(map(int,input().split()))
t = 0
l = 0
for i in a:
    if i % 5 == 0:
        t+=i
        l+=1
if t == 0:
    print("Khong co so chia het cho 5")
else:
    print(t/l)