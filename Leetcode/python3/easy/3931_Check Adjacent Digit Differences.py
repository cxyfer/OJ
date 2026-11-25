#
# @lc app=leetcode id=3931 lang=python3
#
# [3931] Check Adjacent Digit Differences
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def isAdjacentDiffAtMostTwo(self, s: str) -> bool:
        return all(abs(a - b) <= 2 for a, b in pairwise(map(int, s)))
# @lc code=end

