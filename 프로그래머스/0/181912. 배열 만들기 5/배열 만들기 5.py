def solution(intStrs, k, s, l):
    p = []
    for x in intStrs:
        y = x[s:s+l]
        y = int(y)
        if y>k :
            p.append(y)
    return p            
        
