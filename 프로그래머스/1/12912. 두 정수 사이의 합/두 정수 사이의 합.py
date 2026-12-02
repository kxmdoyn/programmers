def solution(a, b):
    answer = 0
    if a < b :
        k = a
        while k<=b:
            answer+=k
            k+=1
    elif b<a: 
        k = b
        while k<=a:
            answer+=k
            k+=1
    else:
        answer = a
            
    return answer