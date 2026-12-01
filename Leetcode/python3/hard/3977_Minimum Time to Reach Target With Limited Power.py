#
# @lc app=leetcode id=3977 lang=python3
#
# [3977] Minimum Time to Reach Target With Limited Power
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def minTimeMaxPower(self, n: int, edges: List[List[int]], power: int, cost: List[int], source: int, target: int) -> List[int]:
        g = [[] for _ in range(n)]
        for u, v, w in edges:
            g[u].append((v, w))

        dist = [[inf] * (power + 1) for _ in range(n)]
        dist[source][0] = 0

        hp = [(0, 0, source)]
        while hp:
            d, e, u = heappop(hp)

            if u == target:
                return [d, power - e]

            ne = e + cost[u]
            if d > dist[u][e] or ne > power:
                continue

            for v, w in g[u]:
                nd = d + w
                if nd < dist[v][ne]:
                    dist[v][ne] = nd
                    heappush(hp, (nd, ne, v))

        return [-1, -1]
# @lc code=end

