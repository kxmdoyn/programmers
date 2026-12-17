def solution(my_string, queries):
    for i, k in enumerate(queries):
        [a,b] = k 
        c = list(my_string[a:b+1])
        c.reverse()
        c = ''.join(c)
        c = str(c)
        x = my_string[0:a]
        y = my_string[b+1:]
        my_string = x+c+y
 
    return my_string