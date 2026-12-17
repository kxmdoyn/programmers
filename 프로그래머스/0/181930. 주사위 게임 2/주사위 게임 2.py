def solution(a, b, c):
    x = 0
    k = len(set([a,b,c]))
    if k == 3:
        x = a+b+c
    elif k==2 :
        x = (a+b+c) *(a**2+b**2+c**2)
    elif k==1:
        x = (a+b+c) *(a**2+b**2+c**2) *(a**3+b**3+c**3)
    return x