#
# @lc app=leetcode id=207 lang=python3
#
# [207] Course Schedule
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def canFinish(self, n: int, prerequisites: List[List[int]]) -> bool:
        g = [[] for _ in range(n)]
        for v, u in prerequisites:
            g[u].append(v)

        vis = [False] * n
        in_st = [False] * n

        def dfs(u: int) -> bool:
            vis[u] = True
            in_st[u] = True
            for v in g[u]:
                if in_st[v]:
                    return True
                if not vis[v] and dfs(v):
                    return True
            in_st[u] = False
            return False

        for u in range(n):
            if vis[u]:
                continue
            if dfs(u):
                return False
        return True
# @lc code=end

