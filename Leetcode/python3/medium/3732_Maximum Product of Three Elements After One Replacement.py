#
# @lc app=leetcode id=3732 lang=python3
#
# [3732] Maximum Product of Three Elements After One Replacement
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # return reduce(mul, nlargest(2, map(abs, nums))) * int(1e5)
        mx1 = mx2 = 0
        for x in map(abs, nums):
            x = abs(x)
            if x > mx1:
                mx1, mx2 = x, mx1
            elif x > mx2:
                mx2 = x
        return mx1 * mx2 * int(1e5)
# @lc code=end