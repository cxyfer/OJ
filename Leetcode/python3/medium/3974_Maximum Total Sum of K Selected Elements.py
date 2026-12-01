#
# @lc app=leetcode id=3974 lang=python3
#
# [3974] Maximum Total Sum of K Selected Elements
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def maxSum(self, nums: list[int], k: int, mul: int) -> int:
        ans = 0
        # for x in nlargest(k, nums):
        nums.sort(reverse=True)
        for x in nums[:k]:
            if mul > 1:
                ans += x * mul
                mul -= 1
            else:
                ans += x
        return ans
# @lc code=end

