#
# @lc app=leetcode id=278 lang=python3
#
# [278] First Bad Version
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
def isBadVersion(version: int) -> bool:
    raise NotImplementedError  # This is a placeholder for the actual implementation of the isBadVersion API, which is provided by the problem statement.
# @lc code=start
# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:


class Solution:
    def firstBadVersion(self, n: int) -> int:
        # return bisect_left(range(n + 1), True, key=isBadVersion, lo=1)
        left, right = 1, n
        while left <= right:
            mid = (left + right) // 2
            if isBadVersion(mid):
                right = mid - 1
            else:
                left = mid + 1
        return left
# @lc code=end

