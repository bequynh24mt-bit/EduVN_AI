ds = list(map(int, input("Nhập các phần tử của mảng (cách nhau bởi dấu cách): ").split()))
t = 0
i = 1
for j in ds:
    if i % 2 == 1:
        t+=j
    i+=1

print(t)