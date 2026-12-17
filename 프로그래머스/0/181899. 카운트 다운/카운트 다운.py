'''start_num, end_num,, start_num에서 end_num까지 1씩 감소하는 ,,, '''
def solution(start_num, end_num):
    answer = []

    for i in range(start_num,end_num-1,-1):
        answer.append(i)        
    return answer