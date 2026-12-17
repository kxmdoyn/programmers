def solution(num_list):
    x = list()
    y = list()
    for i in range(len(num_list)):
        if num_list[i]%2==0:
            x.append(str(num_list[i]))
        else :
            y.append(str(num_list[i]))
    k = int("".join(x)) + int("".join(y))
    return k