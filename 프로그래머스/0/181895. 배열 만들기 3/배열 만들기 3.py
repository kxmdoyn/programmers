def solution(arr, intervals):
    answer = []
    for p,q in enumerate(intervals):
        a,b = q
        arr1= arr[a:b+1]
        answer.extend(arr1)
    return answer