def solution(n, control):
    for i,k in enumerate(control):
        if k == 'w' :
            n+=1
        elif k == 's':
            n-=1
        elif k == 'd':
            n+=10
        else :
            n-=10
    return n