def solution(numLog):
    n = list()

    for i in range(1, len(numLog)):
        if (numLog[i]-numLog[i-1]) == 1  :
            n.append('w')
        elif (numLog[i]-numLog[i-1]) == -1  :
            n.append('s')
        elif (numLog[i]-numLog[i-1]) == 10  :
            n.append('d')
        else :
            n.append('a')

    return ''.join(n)