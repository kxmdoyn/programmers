"""약수를 입력받기 ,, 나눠, 2로 나눠, 안나눠지면 """
def solution(n):
    a = 0
    for i in range(n):
        i+=1
        if n%i == 0:
            a += i
    
    return a
