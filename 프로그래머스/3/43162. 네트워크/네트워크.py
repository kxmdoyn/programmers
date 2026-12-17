def dfs(idx, visited, graph, n):
    visited[idx] = True
    for next in range(n):
        if not visited[next] and graph[idx][next]:
            dfs(next, visited, graph, n)

def solution(n, computers):
    visited = [False] * n
    answer = 0

    for i in range(n):
        if not visited[i]:
            dfs(i, visited, computers, n)
            answer += 1

    return answer