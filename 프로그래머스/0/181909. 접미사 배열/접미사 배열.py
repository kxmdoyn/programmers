'''어떤 문자열에 대해 접미사는 특정 인덱스부터 시작하는 문자열을 의미함, 
'''
def solution(my_string):
    answer = []
    for i in range(len(my_string)):
        a = my_string[i:]
        answer.append(a) 
    
    return sorted(answer)