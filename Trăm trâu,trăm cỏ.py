n = 100
for x in range(n+1):        
    for y in range(n+1):    
        z = n - x - y        
        if 5*x + 3*y + z/3 == n and x > 0 and y > 0 and z > 0:
            print(x, y, z)