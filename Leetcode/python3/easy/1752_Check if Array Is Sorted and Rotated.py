#
# @lc app=leetcode id=1752 lang=python3
# @lcpr version=30204
#
# [1752] Check if Array Is Sorted and Rotated
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def check(self, nums: List[int]) -> bool:
        # return sum(nums[i] > nums[(i + 1) % len(nums)] for i in range(len(nums))) <= 1
        n = len(nums)
        cnt = 0
        for i, x in enumerate(nums):
            if x > nums[(i + 1) % n]:
                cnt += 1
        return cnt <= 1
# @lc code=end

sol = Solution()
print(sol.check([3,4,5,1,2]))
print(sol.check([2,1,3,4]))
print(sol.check([1,2,3]))

#
# @lcpr case=start
# [3,4,5,1,2]\n
# @lcpr case=end

# @lcpr case=start
# [2,1,3,4]\n
# @lcpr case=end

# @lcpr case=start
# [1,2,3]\n
# @lcpr case=end

#

