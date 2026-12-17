''' my_string 과 정수 배열 indices가 주어질때, my_string에서 indices의 원소에 해당하는 인덱스의 글자를 지우고 이어 붙인 문자열을 return하는 solution함수를 작성,,,
my_string[i] != indices[i] 면 추가하는 식으로 
아냐아냐 ,, 이게 아닌디,,   
in을 사용해보아용 '''
def solution(my_string, indices):
    answer = []
    for i in range(len(my_string)):
        if i not in indices :
            answer.append(my_string[i])

            
    return ''.join(answer)