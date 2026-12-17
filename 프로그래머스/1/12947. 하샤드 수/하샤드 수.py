'''하샤드 수 ,, 양의 정수 x가 하샤드수라면 x의 자리수 합으로 x가 나누어져야함,
예를들어 18의 자릿수 합은 1+'''
def solution(x):
    a = 0
    for i in str(x) :
        a += int(i)
    if x % a == 0:
        return True
    return False