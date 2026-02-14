n = int(input())
kq = ""
while n != 0:
    kq += str(n % 5)
    n = n//5

print(kq)