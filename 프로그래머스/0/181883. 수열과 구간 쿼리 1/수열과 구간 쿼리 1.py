'''정수배열 arr와 2차원 정수 배열 queries가 주어짐,, queries의 원소는 ㅎ각각 하나의 zuㅛ'''
def solution(arr, queries):
    for a, b in queries:
        for i in range(a,b+1):
            arr[i] += 1

    return arr