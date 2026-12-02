#
# @lc app=leetcode id=1203 lang=python3
#
# [1203] Sort Items by Groups Respecting Dependencies
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        groups = [[] for _ in range(m + n)]
        for gid, g in enumerate(group):
            if g == -1:
                g = group[gid] = m
                m += 1
            groups[g].append(gid)

        g_g = [[] for _ in range(m)]
        g_i = [[] for _ in range(n)]
        deg_g = [0] * m
        deg_i = [0] * n
        for x, items in enumerate(beforeItems):
            gx = group[x]
            for y in items:
                gy = group[y]
                if gx == gy:
                    g_i[y].append(x)
                    deg_i[x] += 1
                else:
                    g_g[gy].append(gx)
                    deg_g[gx] += 1

        def topologicalSort(g: list[list[int]], deg: list[int], items: list[int]) -> list[int]:
            q = deque([item for item in items if deg[item] == 0])
            res = []
            while q:
                u = q.popleft()
                res.append(u)
                for v in g[u]:
                    deg[v] -= 1
                    if deg[v] == 0:
                        q.append(v)
            return res if len(res) == len(items) else []

        order_g = topologicalSort(g_g, deg_g, list(range(m)))
        if not order_g:
            return []

        ans = []
        for g in order_g:
            if not groups[g]:
                continue
            order_i = topologicalSort(g_i, deg_i, groups[g])
            if not order_i:
                return []
            ans.extend(order_i)
        return ans
# @lc code=end

