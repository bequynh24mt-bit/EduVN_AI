m = int(input())
n = int(input())
k = int(input())

m1 = m // k
n1 = n // k

S_mn = m * n
S_k = (k * k) * (m1 * n1)

print(S_mn - S_k)
