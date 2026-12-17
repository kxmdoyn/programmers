def solution(l, r):
    d = list()
    for i in range(l, r+1):
        n = list()              # ← 매 숫자마다 새로 비우기
        i_str = str(i)           # ← i는 보존, 문자열은 새 변수에
        for k in i_str:
            if k == "0" or k == "5":
                n.append(k)
        # ← join과 판단은 반복문 "밖"에서!
        n = "".join(n)
        if len(n) == len(i_str):    # 모든 글자가 다 모였는지 체크
            d.append(int(n))
    if len(d) == 0:
        d = [-1]

    return d