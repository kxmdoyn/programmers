def solution(arr):
    answer = arr
    if len(arr)>1:
        k = min(arr)
        answer.remove(k)
    elif len(arr) == 1:
        answer =[-1]
    return answer