'''num_list와 정수 n이 주어질때, num_list 를 n번째 원소 이후의 원소들과 n번째까지의 원소들로 나워 n번째 원소 이후의 원소드을 n번째까지의 원소들 앞에 부팅
num_list와 정수n이 주어질때 n번째 원소 이후의 원소들과 n
'''
def solution(num_list, n):
    a = num_list[n:]
    b = num_list[:n]
    return a+b