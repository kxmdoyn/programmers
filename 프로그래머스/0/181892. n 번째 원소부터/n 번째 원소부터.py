'''
num_list와 정수 n이 주어질때, n번째 원소부터 마지막 원소까지의 모든 원소를 담은 리스트를 리턴
하도록 솔루션 함수 완성,,, 
n번째 원소~~ 마지막'''
def solution(num_list, n):
    
    num_list = num_list[n-1:]
    
    return num_list