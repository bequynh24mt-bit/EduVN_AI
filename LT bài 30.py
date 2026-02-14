n = int(input())
t = n
for i in range(1,n//2+1):
    if n % i == 0:
        t+=i
print(t)