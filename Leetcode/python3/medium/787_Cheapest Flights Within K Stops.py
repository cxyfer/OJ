#
# @lc app=leetcode.cn id=787 lang=python3
#
# [787] Cheapest Flights Within K Stops
#
# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
1. BFS + Pruning
    - Time: O(k * n^2)
    - Space: O(n)
2. Dynamic Programming
    - 令dp[i][k] 表示 在 k 步內，從 src 到 i 的最小花費
    - 經過 k 個中轉站，即 k+1 步 (包含終點)
    - 可以發現 dp[i][k] 只和 dp[i][k-1] 有關，所以可以優化成一維陣列
    - Time: O((n+m)k)
    - Space: O(nk)
3. Bellman-Ford
    - Time: O(n * m * k)
    - Space: O(n)
4. Bellman-Ford without building graph
    - Time: O(n * m * k)
    - Space: O(n)
5. SPFA (Bellman-Ford + Queue)
    - 每輪只從上一輪鬆弛過的節點出發，並用 prev_dist 限制每輪最多走一條邊
    - Time: O(k * m)
    - Space: O(n + m)
https://leetcode.cn/problems/cheapest-flights-within-k-stops/solutions/956113/tong-ge-lai-shua-ti-la-yi-ti-si-jie-bfs-deqpt
"""
# @lc code=start
class Solution1:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        g = defaultdict(list)
        for u, v, w in flights:
            g[u].append((v, w))

        dist = [inf] * n  # Initialize distance
        dist[src] = 0
        q = deque([(src, 0, 0)])  # BFS
        while q:
            u, d, s = q.popleft()
            if s > k:  # Pruning
                break
            for v, w in g[u]:
                if dist[v] > d + w:
                    dist[v] = d + w
                    q.append((v, dist[v], s + 1))
        return dist[dst] if dist[dst] < inf else -1


class Solution2:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        f = [[inf] * (k + 2) for _ in range(n)]  # k+2 是因為 k+1 步 (包含終點)
        f[src][0] = 0
        for t in range(1, k + 2):
            for u, v, w in flights:
                f[v][t] = min(f[v][t], f[u][t - 1] + w)
        ans = min(f[dst][t] for t in range(1, k + 2))
        return ans if ans < inf else -1


class Solution3:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        g = [[inf] * n for _ in range(n)]
        for u, v, w in flights:
            g[u][v] = min(g[u][v], w)

        dist = [inf] * n
        dist[src] = 0

        while k >= 0:
            prev_dist = dist[:]
            for i in range(n):
                for j in range(n):
                    if prev_dist[i] + g[i][j] < dist[j]:
                        dist[j] = prev_dist[i] + g[i][j]
            k -= 1
        return dist[dst] if dist[dst] < inf else -1


class Solution4:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        dist = [inf] * n
        dist[src] = 0

        while k >= 0:
            prev_dist = dist[:]
            for u, v, w in flights:
                if prev_dist[u] + w < dist[v]:
                    dist[v] = prev_dist[u] + w
            k -= 1
        return -1 if dist[dst] == float("inf") else dist[dst]


class Solution5:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        g = [[] for _ in range(n)]
        for u, v, w in flights:
            g[u].append((v, w))

        dist = [inf] * n
        dist[src] = 0
        q = deque([src])

        while q and k >= 0:
            prev = dist[:]
            in_q = [False] * n
            for _ in range(len(q)):
                u = q.popleft()
                for v, w in g[u]:
                    if prev[u] + w < dist[v]:
                        dist[v] = prev[u] + w
                        if not in_q[v]:
                            in_q[v] = True
                            q.append(v)
            k -= 1
        return -1 if dist[dst] == inf else dist[dst]


# Solution = Solution1
# Solution = Solution2
# Solution = Solution3
# Solution = Solution4
Solution = Solution5
# @lc code=end

sol = Solution()

print(sol.findCheapestPrice(4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1))  # 700
print(sol.findCheapestPrice(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1))  # 200
print(sol.findCheapestPrice(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0))  # 500
print(sol.findCheapestPrice(4, [[0, 1, 1], [0, 2, 5], [1, 2, 1], [2, 3, 1]], 0, 3, 1))  # 6