n, k = map(int,input().split())
ds = []
for i in range(5):
    i = list(map(int,input().split()))
    ds.append(i)
# ds = [
#     [5, 13, 13, 10],
#     [15, 12, 16, 10],
#     [14, 9, 17, 5],
#     [3, 8, 6, 3],
#     [11, 4, 14, 2]
# ]

# print(ds)

x = min(i[0] for i in ds)
y = max(i[1] for i in ds) 
x2 = max(i[2] for i in ds)
y2 = min(i[3] for i in ds)

x = x - k
y = y + k
x2  =  x2 +k
y2 = y2 - k

print("Kết quả:")
print(x, y, x2, y2)