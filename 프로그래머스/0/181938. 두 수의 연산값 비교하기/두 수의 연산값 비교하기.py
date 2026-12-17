def solution(a, b):
    answer = 0 
    c = int(str(a) +str(b))
    e = 2*a*b
    if c>=e :
        answer = c
    else: 
        answer=  e
   
    return answer