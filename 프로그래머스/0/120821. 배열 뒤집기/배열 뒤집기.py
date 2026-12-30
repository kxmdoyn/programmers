def solution(num_list):
    answer = []
    a = len(num_list)
    for i in range(a):
        answer.append(num_list[a-i-1])        
    return answer