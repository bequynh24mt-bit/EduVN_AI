a,b,c = map(int,input().split())
T_a = 0
T_b = 0
T_c = 0

for i in range(1,max(a,b,c)+1):
    if a % i == 0:
        T_a += i 
    if b % i == 0:
        T_b += i
    if c % i == 0:
        T_c +=i
print(max(T_a, T_b, T_c))