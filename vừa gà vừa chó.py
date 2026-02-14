n = 36
for i in range(n+1):
    for j in range(n+1):
        if i*2 + j*4 == 100 and i+j == n:
            print(i,j)
            break
    if i*2 + j*4 == 100 and i+j == n:
        break