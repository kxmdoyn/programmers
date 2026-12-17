'''arr과 query가 주어짐
query를 순회하면서 작업을 반복함,
짝수 인덱스에서는 arr에서 query[i]번 인덱스를 제외하고 배열의 query[i]번 인덱스 뒷부분을 잘라서 버림 arr에서 query[i] +1번 인덱스부터 나오기 
홀수에서는 0:query[i] 까지  '''
def solution(arr, query):

    for i in range(len(query)):
        a= query[i]
        if i % 2 == 0:
            arr = arr[0:a+1]
        else:
            arr = arr[a:]
    return arr