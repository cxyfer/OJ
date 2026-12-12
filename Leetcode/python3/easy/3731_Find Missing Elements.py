#
# @lc app=leetcode id=3731 lang=python3
#
# [3731] Find Missing Elements
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        st = set(nums)
        mx, mn = max(st), min(st)
        return [x for x in range(mn, mx + 1) if x not in st]
# @lc code=end

