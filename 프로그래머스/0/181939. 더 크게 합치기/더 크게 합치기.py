def solution(a, b):
    a= str(a)
    b= str(b)
    c = int(a+b)
    d = int(b+a)
    if c > d :
            answer = c
    else :
            answer = d
            
    return answer