#
# @lc app=leetcode id=1202 lang=python3
#
# [1202] Smallest String With Swaps
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)

        # DSU
        fa = list(range(n))

        def find(x: int) -> int:
            if fa[x] != x:
                fa[x] = find(fa[x])
            return fa[x]

        def union(x: int, y: int) -> None:
            fx, fy = find(x), find(y)
            if fx == fy:
                return
            fa[fy] = fx

        for a, b in pairs:
            union(a, b)

        comps = [[] for _ in range(n)]
        for i in range(n):  # 讓 comps[find(i)] 自然有序
            comps[find(i)].append(i)

        ans = [""] * n
        for comp in comps:
            if not comp:
                continue
            vals = sorted(s[i] for i in comp)
            for i, v in zip(comp, vals):
                ans[i] = v

        return "".join(ans)
# @lc code=end

