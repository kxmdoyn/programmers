def solution(str1, str2):
    k = list()
    j = len(str1)
    for i in range(j):
        k.append(str1[i])
        k.append(str2[i])
     
    k = "".join(k) 
    answer = k
    return answer