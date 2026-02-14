from math import gcd
n = int(input())
m = int(input())
print(gcd(n, m))
print(f"{gcd(n,m)} to, moi to {int(n/gcd(n,m))} nam va {int(m/gcd(n,m))} nu")