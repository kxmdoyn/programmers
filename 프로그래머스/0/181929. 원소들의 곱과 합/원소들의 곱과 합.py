def solution(num_list):
    x = 1
    y = 0
    z = 0
    for i in range(len(num_list)):
        x = x* num_list[i]
        y = y+num_list[i]
    y = y**2
    if x<y :
       z = 1 
    return z