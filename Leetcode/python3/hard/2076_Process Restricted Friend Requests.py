#
# @lc app=leetcode id=2076 lang=python3
#
# [2076] Process Restricted Friend Requests
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution1:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        q = len(requests)

        fa = list(range(n))
        sz = [1] * n

        def find(x: int) -> int:
            if fa[x] != x:
                fa[x] = find(fa[x])
            return fa[x]

        ans = [True] * q
        for i, (x, y) in enumerate(requests):
            fx, fy = find(x), find(y)
            if fx == fy:  # 已經在同一個連通分量中
                continue

            if sz[fx] < sz[fy]:
                fx, fy = fy, fx

            for u, v in restrictions:
                u, v = find(u), find(v)
                if u == fx and v == fy or u == fy and v == fx:
                    ans[i] = False
                    break
            else:
                fa[fy] = fx
                sz[fx] += sz[fy]
        return ans


class Solution2:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        q = len(requests)

        fa = list(range(n))
        sz = [1] * n

        def find(x: int) -> int:
            if fa[x] != x:
                fa[x] = find(fa[x])
            return fa[x]

        # 用 bitmask 來維護連通分量中所有的點、以及禁止合併的點集合
        comp = [1 << i for i in range(n)]
        ban = [0 for _ in range(n)]
        for x, y in restrictions:
            ban[x] |= 1 << y
            ban[y] |= 1 << x

        ans = [True] * q
        for i, (x, y) in enumerate(requests):
            fx, fy = find(x), find(y)
            if fx == fy:  # 已經在同一個連通分量中
                continue

            if ban[fx] & comp[fy]:  # 無法合併
                ans[i] = False
                continue

            if sz[fx] < sz[fy]:
                fx, fy = fy, fx

            comp[fx] |= comp[fy]
            ban[fx] |= ban[fy]
            fa[fy] = fx
            sz[fx] += sz[fy]
        return ans


# Solution = Solution1
Solution = Solution2
# @lc code=end

