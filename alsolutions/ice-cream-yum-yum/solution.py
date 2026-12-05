def solution():
    n = int(input().strip())
    types = list(map(int, input.split()))
    
    count = 0
    
    if len(types) == n:
        types = sorted(types)
        
        for i in range(len(types)-1):
            count += 1
            
    return count