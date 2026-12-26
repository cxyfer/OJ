#
# @lc app=leetcode id=35 lang=python3
#
# [35] Search Insert Position
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        return bisect_left(nums, target)
# @lc code=end

