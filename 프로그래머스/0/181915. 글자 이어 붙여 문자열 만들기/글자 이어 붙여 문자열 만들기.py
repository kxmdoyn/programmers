def solution(my_string, index_list):
    answer = []
    for i in range (len(index_list)) :
        a = index_list[i]
        b = my_string[a]
        answer.append(b) 
     
    return ''.join(answer)