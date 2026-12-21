'''오늘 해야 할 일이 담기 문자열 todo_list 와 각각의 일을 지금 마쳤는지를 나타내는 
boolean 배열 finished 가 매개변수로 주어질때, todo_list에서 아직 마치지 못한일들을 담은 문자열 배열을 return 하는 solution 함수를 작성해주세요 '''
def solution(todo_list, finished):
    answer = []
    for i in range(len(todo_list)):
        if finished[i] == False:
            answer.append(todo_list[i])
    return answer