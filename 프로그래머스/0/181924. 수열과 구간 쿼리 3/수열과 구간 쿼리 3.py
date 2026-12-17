def solution(arr, queries):
    for d, k in enumerate(queries):
        [i, j]=k
        arr[i], arr[j] = arr[j], arr[i]
        
    answer = arr
    return answer