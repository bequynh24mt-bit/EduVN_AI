s = input()
ds = [int(i) for i in s]  # list of digits

k = 0
digit_to_remove = None

for ch in s:
    if ch == '0':
        k = 1
        digit_to_remove = 0
        break
    elif ch == '5':
        k = 2
        digit_to_remove = 5
        break

if digit_to_remove is not None:
    ds.remove(digit_to_remove)

ds.sort(reverse=True)  # sort list

if k == 1:
    ds.append(0)
    print("".join(map(str, ds)))
elif k == 2:
    ds.append(5)
    print("".join(map(str, ds)))
else:
    print(-1)

