print("Nhập 10 dòng")
k1 = []
for i in range(2):
    n = int(input("Nhập N: "))
    b = int(input("Nhập B: "))
    r = int(input("Nhập R: "))
    t = 0
    for i in range(3):
        t += n**2
        n-=1
    k1.append(abs(t-r-b))
print(k1)