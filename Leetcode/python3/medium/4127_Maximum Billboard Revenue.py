#
# @lc app=leetcode id=4127 lang=python3
#
# [4127] Maximum Billboard Revenue
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
1. 前後綴分解 + 二分查找 / 雙指標(略)
2. 狀態機DP + 二分查找 / 雙指標
"""
# @lc code=start
class Solution1:
    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:
        n = len(positions)

        # 前後綴分解，枚舉 boost ?
        def do(positions, revenue):
            f = [0] * (n + 1)
            for i, (pos, rev) in enumerate(zip(positions, revenue), start=1):
                j = bisect_right(positions, pos - gap)
                f[i] = max(f[i - 1], f[j] + rev)
            return f

        pre = do(positions, revenue)
        suf = do([-x for x in reversed(positions)], revenue[::-1])[::-1]  # 注意這裡要取反

        ans = pre[n]
        for i, x in enumerate(positions):
            l = bisect_right(positions, x - 2 * gap, hi=i)
            r = bisect_left(positions, x + 2 * gap, lo=i + 1)
            ans = max(ans, pre[l] + revenue[i] * boost + suf[r])
        return ans


class Solution2:
    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:
        n = len(positions)
        f = [[0] * 3 for _ in range(n + 1)]

        for i, (pos, rev) in enumerate(zip(positions, revenue), start=1):
            k1 = bisect_right(positions, pos - gap, hi=i)
            k2 = bisect_right(positions, pos - 2 * gap, hi=i)
            f[i][0] = max(f[i - 1][0], f[k1][0] + rev)
            f[i][1] = max(f[i - 1][1], f[k2][0] + boost * rev)
            f[i][2] = max(f[i - 1][2], f[k1][2] + rev, f[k2][1] + rev)

        return max(f[n][1], f[n][2])


class Solution3:
    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:
        n = len(positions)
        f = [[0] * 3 for _ in range(n + 1)]

        k1 = k2 = 0
        for i, (pos, rev) in enumerate(zip(positions, revenue), start=1):
            while k1 < i and positions[k1] <= pos - gap:
                k1 += 1
            while k2 < i and positions[k2] <= pos - 2 * gap:
                k2 += 1
            f[i][0] = max(f[i - 1][0], f[k1][0] + rev)
            f[i][1] = max(f[i - 1][1], f[k2][0] + boost * rev)
            f[i][2] = max(f[i - 1][2], f[k1][2] + rev, f[k2][1] + rev)

        return max(f[n][1], f[n][2])


# Solution = Solution1
# Solution = Solution2
Solution = Solution3
# @lc code=end

