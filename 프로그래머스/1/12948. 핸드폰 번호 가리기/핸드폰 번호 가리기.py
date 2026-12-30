def solution(phone_number):
    return "*"*(len(phone_number)-4)+phone_number[-4:]


#뒤에 4자리는 뺌(phone_number[-4:0])
#앞에 숫자는 *로(전체 숫자 개수에서 4개 제외)
