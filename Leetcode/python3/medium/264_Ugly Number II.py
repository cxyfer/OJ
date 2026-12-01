#
# @lc app=leetcode id=264 lang=python3
#
# [264] Ugly Number II
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
1. Merge 3 sorted list
   註：官解中稱為 DP 作法
2. Heap
"""
# @lc code=start
class Solution1:
    def nthUglyNumber(self, n: int) -> int:
        p2 = p3 = p5 = 0  # Pointers
        nums = []
        cur2 = cur3 = cur5 = 1
        for _ in range(n):
            ugly = min(cur2, cur3, cur5)
            nums.append(ugly)
            if ugly == cur2:
                cur2 = nums[p2] * 2
                p2 += 1
            if ugly == cur3:
                cur3 = nums[p3] * 3
                p3 += 1
            if ugly == cur5:
                cur5 = nums[p5] * 5
                p5 += 1
        return nums[n - 1]


class Solution2:
    def nthUglyNumber(self, n: int) -> int:
        vis = set()
        hp = [1]
        for _ in range(n):
            ugly = heappop(hp)
            for factor in [2, 3, 5]:
                new_ugly = ugly * factor
                if new_ugly not in vis:
                    vis.add(new_ugly)
                    heappush(hp, new_ugly)
        return ugly


# Solution = Solution1
Solution = Solution2
# @lc code=end

