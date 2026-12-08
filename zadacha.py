cubes = int(input())

step = 1
sum = 0

while True:
    
    sum += step  
    
    if cubes <= sum:
        print(sum == cubes)
        break
    
    step += 1 
    
        