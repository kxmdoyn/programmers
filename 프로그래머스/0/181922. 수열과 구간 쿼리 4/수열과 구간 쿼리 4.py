def solution(arr, queries):
    x = list()
    y=list()
    for j,(s,e,k) in enumerate(queries):
        for i in range (s,e+1):
            if i%k==0:
                arr[i] += 1
    return arr