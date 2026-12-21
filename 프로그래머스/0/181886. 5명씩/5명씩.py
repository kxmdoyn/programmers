def solution(names):
    answer = []
    for i in range(0,len(names),5):
        j = names[i]
        answer.append(j)
        if i> len(names) :
            break
            
    return answer