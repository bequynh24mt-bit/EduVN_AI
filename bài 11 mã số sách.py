ds = []
n = int(input("Số dòng: ").strip())
for _ in range(n):
    s = input().strip()
    ds.append(s)

ds1 = []
for i in ds:
    t = 0
    for j in i:
        if j.isalpha() and j.isupper():
            t+=1
        elif j.isdigit() and t ==2:
            if i[2] == "0" and i[3] == "0" and i[4] =="0":
                ds1.append(i)
                break
        else:
            if t ==2:
                break
            else:
                ds1.append(i)
                break
print("Kết quả:")
for i in ds1:
    print(i)