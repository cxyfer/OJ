#
# @lc app=leetcode id=4125 lang=python3
#
# [4125] Find the Mirror Exception
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        vis = set(nums)
        for x in nums:
            y = 0
            v = x
            while v:
                v, d = divmod(v, 10)
                y = y * 10 + d
            if y not in vis:
                return x
        return -1
# @lc code=end

