s = str(input())
so = []
chu = []

i = 0
while i < len(s):
    num = ""
    while i < len(s) and s[i].isdigit():
        num += s[i]
        i += 1
    if num != "":
        so.append(int(num))
    if i < len(s) and s[i].isalpha():
        chu.append(s[i])
        i += 1

s = ""

for i in range(len(so)):
    s += chu[i] * so[i]
t = ""
for i in s:
    if i == "T":
        t += "A"
    elif i == "A":
        t+="T"
    elif i == "G":
        t+="C"
    elif i == "C":
        t+="G"
print(t)
