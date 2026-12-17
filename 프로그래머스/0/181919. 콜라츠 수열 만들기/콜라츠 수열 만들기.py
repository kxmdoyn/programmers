def solution(n):
    k = [n]

    def recur(n):
        if n == 1:
            return

        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1

        k.append(n)
        recur(n)

    recur(n)
    return k