from math import inf
from heapq import heappush, heappop


def solve():
    n, m = map(int, input().split())
    stones = [list(map(int, input().split())) for _ in range(m)]

    x0, y0, c0 = stones[0]
    if x0 == y0:
        print(c0)
        return

    g = [[] for _ in range(n + 1)]
    for u, v, w in stones[1:]:
        g[u].append((v, w))

    dist = [inf] * (n + 1)
    dist[y0] = c0
    hp = [(c0, y0)]
    while hp:
        d, u = heappop(hp)
        if d > dist[u]:
            continue
        if u == x0:
            print(d)
            break
        for v, w in g[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heappush(hp, (dist[v], v))
    else:
        print(-1)


if __name__ == "__main__":
    solve()
