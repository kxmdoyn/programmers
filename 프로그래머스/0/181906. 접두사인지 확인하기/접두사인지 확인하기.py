def solution(my_string, is_prefix):
    p = []
    for i in range(len(my_string)):
        p.append(my_string[:i+1])
    for j in range(len(p)):
        if p[j] == is_prefix:
            return 1
    return 0