def solution(num_list):
    k =len(num_list) -1
    if num_list[k] > num_list[k-1]:
        answer = num_list[k]-num_list[k-1]
    else:
        answer = (num_list[k])*2
            
    num_list.append(answer)
    return num_list