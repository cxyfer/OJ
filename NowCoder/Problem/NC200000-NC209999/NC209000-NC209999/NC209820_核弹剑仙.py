from collections import deque


def solve():
    n, m = map(int, input().split())

    rg = [[] for _ in range(n)]
    for _ in range(m):
        u, v = map(lambda x: int(x) - 1, input().split())
        rg[v].append(u)

    ans = [0] * n
    for i in range(n):
        # 用 BFS 或 DFS 計算 i 的祖先節點數量
        vis = [False] * n
        vis[i] = True
        q = deque([i])
        cnt = 0
        while q:
            u = q.popleft()
            for v in rg[u]:
                if vis[v]:
                    continue
                vis[v] = True
                cnt += 1
                q.append(v)
        ans[i] = cnt

    print(*ans, sep="\n")


if __name__ == "__main__":
    solve()
