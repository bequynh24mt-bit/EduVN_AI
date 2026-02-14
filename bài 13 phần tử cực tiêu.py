m,n=map(int,input().split())
k = []
for _ in range(m):
    row = list(map(int, input().split()))
    k.append(row)
kq =[]
for i in range(0,m):
	for j in range(0,n):
		so = k[i][j]
		tmp =True
		if i-1 >= 0 and so > k[i-1][j]:
			tmp =False
		if j-1 >= 0 and so > k[i][j-1]:
			tmp =False
		if i-1 >= 0 and j-1 >= 0 and so > k[i-1][j-1]:
			tmp =False
		if i+1 < m and so > k[i+1][j]:
			tmp =False
		if j+1 <n and so > k[i][j+1]:
			tmp =False
		if i+1 < m  and  j+1 <n and so > k[i+1][j+1]:
			tmp =False
		if tmp== True:
			vitri1 = f"{i+1} {j+1}"
			kq.append(vitri1)
print(len(kq))
for r in kq:
    print(r)