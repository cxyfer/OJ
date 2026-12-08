#
# @lc app=leetcode id=2256 lang=python3
#
# [2256] Minimum Average Difference
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        pre = 0
        suf = sum(nums)
        ans, min_d = 0, inf
        for i, x in enumerate(nums):
            pre += x
            suf -= x
            d = abs(pre // (i + 1) - (suf // (n - 1 - i) if i < n - 1 else 0))
            if d < min_d:
                min_d = d
                ans = i
        return ans
# @lc code=end

sol = Solution()
print(sol.minimumAverageDifference([2, 5, 3, 9, 5, 3]))  # 3