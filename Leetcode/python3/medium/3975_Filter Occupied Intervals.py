#
# @lc app=leetcode id=3975 lang=python3
#
# [3975] Filter Occupied Intervals
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
本題為以下兩題的組合：
- 56. Merge Intervals
- 1272. Remove Interval (Premium)
"""
# @lc code=start
class Solution1:
    def filterOccupiedIntervals(self, intervals: List[List[int]], freeStart: int, freeEnd: int) -> List[List[int]]:
        # 56. Merge Intervals
        intervals.sort(key=lambda x: x[0])
        merged = []
        for l, r in intervals:
            if not merged or l > merged[-1][1] + 1:
                merged.append([l, r])
            else:
                merged[-1][1] = max(merged[-1][1], r)

        ans = []
        for l, r in merged:
            if r < freeStart or freeEnd < l:
                ans.append([l, r])
            else:
                if l < freeStart:
                    ans.append([l, freeStart - 1])
                if freeEnd < r:
                    ans.append([freeEnd + 1, r])
        return ans


class Solution2:
    def filterOccupiedIntervals(self, intervals: List[List[int]], freeStart: int, freeEnd: int) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        ans = []

        def add(l, r):
            if r < freeStart or freeEnd < l:
                ans.append([l, r])
            else:
                if l < freeStart:
                    ans.append([l, freeStart - 1])
                if freeEnd < r:
                    ans.append([freeEnd + 1, r])

        left, right = intervals[0]
        for l, r in intervals[1:]:
            if l > right + 1:
                add(left, right)
                left, right = l, r
            else:
                right = max(right, r)
        add(left, right)
        return ans


# Solution = Solution1
Solution = Solution2
# @lc code=end

