'''어떤 문자열에 대해서 접미사는 특정 인덱스부터 시작하는 문자열을 의미함, 
문자열 my_string 과 is_suffix가 주어질때, is_suffix가 my_string의 접미사라면 1을 아니면 0을 리턴하는,, '''
def solution(my_string, is_suffix):
    answer = 0
    b = []
    for i in range(len(my_string)):
        a = my_string[i:]
        b.append(a)
    for j in range(len(b)):
        if b[j] == is_suffix :
            return 1
    return 0