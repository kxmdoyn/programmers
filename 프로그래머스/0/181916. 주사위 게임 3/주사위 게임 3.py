def solution(a, b, c, d):
    cnt = {}
    for x in [a, b, c, d]:
        cnt[x] = cnt.get(x, 0) + 1      # 숫자별 개수 세기

    # 1종류: 모두 같음
    if len(cnt) == 1:
        return 1111 * a

    # 2종류: 3+1 또는 2+2
    if len(cnt) == 2:
        p, q = list(cnt.keys())
        if cnt[p] == 2:                  # 2개 + 2개
            return (p + q) * abs(p - q)
        if cnt[p] == 1:                  # p가 1개짜리면 자리 바꿔서 p를 3개짜리로
            p, q = q, p
        return (10 * p + q) ** 2         # 3개 + 1개

    # 3종류: 2+1+1 → 1개짜리 둘을 곱하기
    if len(cnt) == 3:
        result = 1
        for k, v in cnt.items():
            if v == 1:
                result *= k
        return result

    # 4종류: 모두 다름
    return min(a, b, c, d)