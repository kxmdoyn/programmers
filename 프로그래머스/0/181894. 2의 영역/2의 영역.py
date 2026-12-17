'''arr 주어짐 배열안의 2가 포함도니 '''
def solution(arr):
    com2 = []
    for i in range(len(arr)):
        if arr[i] == 2 :
            com2.append(i)
        
    if len(com2) == 0:
        return [-1]
    elif len(com2) ==1:
        return [2]
    else : 
        p = com2[0]
        q = com2[-1]
        answer = arr[p:q+1]
        return answer