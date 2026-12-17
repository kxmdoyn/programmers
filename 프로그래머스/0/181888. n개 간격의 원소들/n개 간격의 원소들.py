'''num_list와 정수 n이 주어질때, num_list의 첫번째 원소부터 
a~z,,, n개 간격으로 저장되어잉ㅆ는  원소들을 차래로'''
def solution(num_list, n):
    answer = []
    a = len(num_list)
    k = 0
    while k*n < a:
        answer.append(num_list[k*n])
        k += 1
    return answer