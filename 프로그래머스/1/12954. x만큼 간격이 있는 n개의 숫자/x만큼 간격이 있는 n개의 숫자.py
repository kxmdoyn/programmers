'''solution은 정수 x와 자연수 n을 입력받아, '''
def solution(x, n):
    answer = []
    for i in range(n):
        answer.append(x+(i*x))
    return answer