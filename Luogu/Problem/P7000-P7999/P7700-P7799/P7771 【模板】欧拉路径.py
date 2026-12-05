"""
P7771 【模板】欧拉路径
https://www.luogu.com.cn/problem/P7771
Python AC (用 Stack 取代 DFS) / C++ AC

注意本題沒有保證一定存在，因此相比 LeetCode 上的那幾題類題會多一些判斷是否存在的步驟。
另外本題要求輸出的是節點，而非路徑。

Similar:
- 332. Reconstruct Itinerary
- 2097. Valid Arrangement of Pairs
- 753. Cracking the Safe
"""
from heapq import heappop, heapify


def solve():
    n, m = map(int, input().strip().split())
    g = [[] for _ in range(n)]
    in_deg = [0] * n
    for _ in range(m):
        u, v = map(lambda x: int(x) - 1, input().strip().split())
        g[u].append(v)
        in_deg[v] += 1

    for u in range(n):
        heapify(g[u])

    # Semi-Eulerian graph: 只有 out_deg - in_deg == 1 的點可以作為起點
    # Eulerian graph: 任何點都可以作為起點
    st = -1
    for u, to in enumerate(g):
        if len(to) == in_deg[u] + 1:
            st = u
            break
    else:
        st = 0

    cnt = [0] * 3  # cnt[diff + 1] 統計 diff ∈ {-1, 0, 1} 的節點數
    for u, to in enumerate(g):
        diff = len(to) - in_deg[u]
        if diff < -1 or diff > 1:
            print("No")
            return
        cnt[diff] += 1

    ok = (cnt[0] == n and cnt[1] == cnt[-1] == 0) or (cnt[0] == n - 2 and cnt[1] == cnt[-1] == 1)
    if not ok:
        print("No")
        return

    path = []
    # 有向圖可以省略 used[eid]，因為每條邊只會被使用一次
    # used = [False] * m  # used[eid] 表示第 eid 條邊是否已經使用過

    # def dfs(u):
    #     while g[u]:
    #         v, eid = heappop(g[u])
    #         # if used[eid]:
    #         #     continue
    #         # used[eid] = True
    #         dfs(v)
    #     path.append(u)
    # dfs(st)

    stk = [st]
    while stk:
        u = stk[-1]
        if g[u]:
            v = heappop(g[u])
            stk.append(v)
        else:
            path.append(stk.pop())


    if len(path) == m + 1:
        print(*map(lambda x: x + 1, path[::-1]))
    else:
        print("No")


if __name__ == "__main__":
    solve()
