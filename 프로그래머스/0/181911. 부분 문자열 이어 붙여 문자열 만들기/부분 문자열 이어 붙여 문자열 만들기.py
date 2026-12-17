'''길이가 같은 [문자열 배열 my_strings]와 [이차원 정수 배열 parts]가 매개 변수로 주어짐,
parts[i] -> s부터 e까지의 부분 문자열을 의미,
각 my_strings의 원소의 parts에 
마이 스트링을 순회해, parts 순회해서  이대로 잘라서, 어팬드로 붙여, join해서 반환'''
def solution(my_strings, parts):
    answer = ''
    for i,(s,e) in enumerate(parts):
        a = my_strings[i][s:e+1]
        answer += a
    return answer