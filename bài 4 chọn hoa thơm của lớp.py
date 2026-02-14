to1 = []
to2 = []
to3 = []
for i in range(1,4):
    n = int(input())
    for j in range(n):
        j = str(input())
        if i ==1:
            to1.append(j)
        elif i ==2:
            to2.append(j)
        else:
            to3.append(j)
diem8= []
diem9= []
diem10= []
a = ""
for i in to1:
    for j in i:
        if j.isalpha() or j == " ":
            a = a+j
        elif j == "-":
            continue
        else:
            if j == "8":
                diem8.append(a)
            elif j =="9":
                diem9.append(a)
            else:
                diem10.append(a)
            a = ""
            break

a = ""
for i in to2:
    for j in i:
        if j.isalpha() or j == " ":
            a = a+j
        elif j == "-":
            continue
        else:
            if j == "8":
                diem8.append(a)
            elif j =="9":
                diem9.append(a)
            else:
                diem10.append(a)
            a = ""
            break

a = ""
for i in to3:
    for j in i:
        if j.isalpha() or j == " ":
            a = a+j
        elif j == "-":
            continue
        else:
            if j == "8":
                diem8.append(a)
            elif j =="9":
                diem9.append(a)
            else:
                diem10.append(a)
            a = ""
            break

print(len(diem8), len(diem9), len(diem10))
print("-".join(diem8))
print("-".join(diem9))
print("-".join(diem10))