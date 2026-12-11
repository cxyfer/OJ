#
# @lc app=leetcode id=1272 lang=python3
#
# [1272] Remove Interval
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
Similar
- 3975. Filter Occupied Intervals (= 56 + 1272)
"""
# @lc code=start
class Solution:
    def removeInterval(self, intervals: list[list[int]], toBeRemoved: list[int]) -> list[list[int]]:
        L, R = toBeRemoved

        ans = []
        for l, r in intervals:
            if r < L or R < l:
                ans.append([l, r])
            else:
                if l < L:
                    ans.append([l, L])
                if R < r:
                    ans.append([R, r])
        return ans
# @lc code=end

