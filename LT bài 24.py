n = str(input())
ds = list(n)
ds_t = []
for i in range(0,int(len(n)/2)):
    ds_t.append(ds[i])
    ds.pop(0)
ds_g = ds.copy()
t_g_1 = ""
t_g_2 = ""
tam = ds_t.copy()
tam.sort(reverse=True)
if tam[0] == ds_t[-1]:
    t_g_1 = "Tăng"
tam = ds_g.copy()
tam.sort(reverse=False)
if tam[0] == ds_g[-1]:
    t_g_1 = "Giam"
if not t_g_1 == t_g_2 and not ds_t[-1] < ds_g[0]:
    print("YES")
else:
    print("NO")
