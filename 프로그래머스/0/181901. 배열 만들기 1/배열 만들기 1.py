'''n,k [1<= x <= n]이하의 정수 중에서 k의 배수를 오름차순으로 저장한 배열
1부터 n까지 인데,, k 는 더 작아야하고,, k, [k*i]  
'''
def solution(n, k):
    answer = []
    j = 1
    for i in range(1,n+1,k):
        if n>=(k*j):
            answer.append(k*j)
        j+=1
        
    return sorted(answer)