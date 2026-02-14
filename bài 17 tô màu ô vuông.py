count = 0 
for a in range(1,5):
    for b in range(1,5):
        for c in range(1,5):
            for d in range(1,5):
                if a != b and a != c and d != b and d !=c:
                    count+=1

print(count)