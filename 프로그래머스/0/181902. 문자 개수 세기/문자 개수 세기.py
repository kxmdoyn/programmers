''' 마이스트링,에서 A의 개수, B의 개수, Z의 개수, a의 개수,,,
문제 아이디어,, my_string 길이만큼 순회하면서,,,
아니다 52개가 길이로 잡히고 52[0] = mystring[i]해서 append,, 하나씩 체크 후  1씩 추가'''
def solution(my_string):
    alpabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    answer = [0]*52

    for i in range(len(alpabet)):
        for j in range(len(my_string)):
            if alpabet[i] == my_string[j]:
                answer[i] += 1 

    return answer
