from datetime import datetime 
n = input().strip()
d,m,y = map(int,n.split("."))
ngwc = datetime(2022,11,21)
nght = datetime(y,m,d)

print((ngwc - nght).days)