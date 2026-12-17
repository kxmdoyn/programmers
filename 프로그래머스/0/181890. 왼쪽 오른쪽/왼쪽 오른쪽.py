def solution(str_list):
    for i,j in enumerate(str_list):
        if j == "l":
            a = str_list[:i]
            return a
        elif j == "r":
            a = str_list[i+1:]
            return a
    return []