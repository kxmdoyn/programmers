def solution(a, d, included):
    k=0
    for i in range(len(included)):
        if included[i]==True:
            k =k+a + (d*i)
    return k