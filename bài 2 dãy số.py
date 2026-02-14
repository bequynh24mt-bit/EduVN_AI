def snt(x):
    if x < 2:  
        return False
    if x in (2, 3, 5, 7): 
        return True
    if x % 2 == 0 or x % 3 == 0 or x % 5 == 0 or x % 7 == 0:
        return False
    
    k = 11
    while k * k <= x:
        if x % k == 0 or x % (k + 2) == 0:  
            return False
        k += 6
    return True


n = int(input())
a = []
for i in range(n):
    i = int(input())
    a.append(i)

print("Số lớn nhất trong dãy là:",max(a))

print("Số lượng các số bằng số lớn nhất trong dãy là:",a.count(max(a)))

slsnt = 0
for i in a:
    if snt(i):
        slsnt +=1

print("Số lượng các số nguyên tố trong dãy là:", slsnt)

dp = [1] * n
for i in range(n):
    for j in range(i):
        if a[j] > a[i]:
            dp[i] = max(dp[i], dp[j] + 1)

print("Dãy con giảm dần dài nhất là:",max(dp))