'''(괄호가 들어감 -> )가 있어야함 '''
def solution(s):
    a = 0
    if s[0] == ")" or len(s)%2!=0:
        return False
    else :
        for i in range(len(s)):
            if s[i] == "(" :
                a +=1
            else :
                a -= 1

            if a == -1:
                return False
            
    return a == 0