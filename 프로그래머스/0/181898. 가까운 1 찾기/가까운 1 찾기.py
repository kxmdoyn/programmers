'''정수 배열 arr,, arr의 원소는 1 또는 0 / 정수 idx가 주어졌을때, idx보다 크거나 같으면서 배열의 값이 1인 ''' 
def solution(arr, idx):
    for i in range(len(arr)):
        if i >= idx and arr[i] == 1 :
            return i
    return -1
