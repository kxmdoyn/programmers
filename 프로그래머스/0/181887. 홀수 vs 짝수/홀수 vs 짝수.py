'''num_list ,, 가장 첫번째 원소를 1번 원소,==[0]
홀수 번째 원소들의 합과 짝수번째 원소들의 합 중 큰 값을 return하도록 solution함수
'''
def solution(num_list):
    p = 0
    q = 0
    for i in range(len(num_list)):
        if i % 2 == 0 :
            p += num_list[i]
        elif i % 2 != 0:
            q += num_list[i]  
    return max(p,q)