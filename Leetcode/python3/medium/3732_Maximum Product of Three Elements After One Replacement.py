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
        hp = nlargest(3, nums, key=abs)
        hp[-1] = int(1e5)
        return reduce(mul, map(abs, hp))
# @lc code=end

