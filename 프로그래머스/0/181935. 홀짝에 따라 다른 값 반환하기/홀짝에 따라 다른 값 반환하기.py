def solution(n):
    k = 0 
    if n%2==1 :
        for i in range(n+1):
            if i % 2 == 1:
                k =k+ i
    else :

        for i in range(n+1):
            if i% 2 ==0:
                k = k+ (i)**2
    return k