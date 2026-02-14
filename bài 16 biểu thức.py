bt = ['+', '-', '*', '/']
ds = []
for i1 in bt:
    for i2 in bt:
        for i3 in bt:
            for i4 in bt:
                for i5 in bt:
                    v = eval(f"((((1{i1}2){i2}3){i3}4){i4}5){i5}6")
                    if v == 35:  
                        ds.append(f"((((1{i1}2){i2}3){i3}4){i4}5){i5}6 = {v}")
print(f"Số cách là {len(ds)}")
for i in ds:
    print(i)