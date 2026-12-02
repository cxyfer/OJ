#
# @lc app=leetcode id=3736 lang=python3
#
# [3736] Minimum Moves to Equal Array Elements III
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def minMoves(self, nums: List[int]) -> int:
        mx = max(nums)
        return sum(mx - x for x in nums)
# @lc code=end

