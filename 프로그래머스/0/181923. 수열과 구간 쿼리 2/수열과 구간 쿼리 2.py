def solution(arr, queries):
    x = list()
    y=list()
    for i,(s,e,k) in enumerate(queries):
        x = list()

        for j in range (s,e+1):
            if arr[j] > k:
                x.append(arr[j])
        if len(x) == 0 :
            y.append(-1)
        else :
            y.append(min(x))
            

    return y