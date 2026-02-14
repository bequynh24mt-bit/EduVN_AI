n = int(input())
a = list(map(int,input().split()))
b = list(map(int,input().split()))
sln = 0
for i in range(1,len(a)):
    for j in range(1,len(a)):
        if i != j:
            if min(a[i]*a[j],b[i]*b[j]) > sln:
                sln = min(a[i]*a[j],b[i]*b[j])
print(sln)