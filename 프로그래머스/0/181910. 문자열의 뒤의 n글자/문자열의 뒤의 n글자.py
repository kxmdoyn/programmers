'''문자열 my_string과 정수 n이 매개변수로 주어질때, my_string 의 뒤의 n 글자로 이루어진 문자열을 return 하는 solution 함수'''
def solution(my_string, n):
    answer = ''
    a = len(my_string)
    answer = my_string[a-n:]
    return answer