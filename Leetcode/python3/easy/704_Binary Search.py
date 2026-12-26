#
# @lc app=leetcode id=704 lang=python3
#
# [704] Binary Search
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # return i if (i := bisect_left(nums, target)) < len(nums) and nums[i] == target else -1
        n = len(nums)
        left, right = 0, n - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] >= target:
                right = mid - 1
            else:
                left = mid + 1
        return left if left < n and nums[left] == target else -1
# @lc code=end

