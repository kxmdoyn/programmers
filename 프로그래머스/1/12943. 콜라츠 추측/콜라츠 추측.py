"""콜라츠, 주어진 수가 1이 될때까지 다음 작업 반복시 모든 수를aksemftn dlTdma
"""
def solution(num):
    a =0
    while num != 1 :
        if a == 500 :
            return -1
        if num % 2 ==0 :
            num = num/2
            a +=1
        else :
            num= (num*3)+1
            a +=1
    return a