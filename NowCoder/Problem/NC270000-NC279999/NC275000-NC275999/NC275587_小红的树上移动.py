from collections import deque

MOD = 998244353


def solve():
    n = int(input())
    g = [[] for _ in range(n)]

    for _ in range(n - 1):
        u, v = map(lambda x: int(x) - 1, input().split())
        g[u].append(v)
        g[v].append(u)

    dist = [-1] * n
    dist[0] = 0
    q = deque([0])
    while q:
        u = q.popleft()
        for v in g[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                q.append(v)

    max_d = max(dist)
    groups = [[] for _ in range(max_d + 1)]
    for u, d in enumerate(dist):
        groups[d].append(u)

    ans = 0
    for d in range(max_d, -1, -1):
        m = len(groups[d])
        leaves = 0
        for u in groups[d]:
            if u == 0 and n == 1 or u != 0 and len(g[u]) == 1:
                leaves += 1
        # ans = (m - leaves) / m * (ans + 1)
        ans = (m - leaves) * pow(m, MOD - 2, MOD) * (ans + 1) % MOD
    print(ans)


if __name__ == "__main__":
    solve()
