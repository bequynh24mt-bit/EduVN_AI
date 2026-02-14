s = str(input())

kq = 1
x = 0 
for i in range(1, len(s)):
    if s[i] > s[i-1]:
        if x == 0 or x == -1:
            kq += 1
            x = 1
        else:
            break
    elif s[i] < s[i-1]:
        if x == 0 or x == 1:
            kq += 1
            x = -1
        else:
            break
    else:
        break

print(kq)
