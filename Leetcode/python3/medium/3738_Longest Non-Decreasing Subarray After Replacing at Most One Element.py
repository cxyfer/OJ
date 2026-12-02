#
# @lc app=leetcode id=3738 lang=python3
#
# [3738] Longest Non-Decreasing Subarray After Replacing at Most One Element
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
1. 前後綴分解
2. 分組循環
3. 狀態機DP

Similar: 
- 3872. Longest Arithmetic Sequence After Changing At Most One Element
- 3830. Longest Alternating Subarray After Removing At Most One Element
- 4127. Maximum Billboard Revenue
"""
# @lc code=start
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        groups = []
        i = 0
        while i < n:
            st = i
            while i + 1 < n and nums[i] <= nums[i + 1]:
                i += 1
            groups.append((st, i))
            i += 1
        ans = min(n, max(r - l + 2 for l, r in groups))
        
        L = [0] * n
        R = [0] * n
        for l, r in groups:
            for i in range(l, r + 1):
                L[i] = l
                R[i] = r
        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, R[i + 1] - L[i - 1] + 1)
        return ans
# @lc code=end
sol = Solution()
print(sol.longestSubarray([1,2,3,1,2]))  # 4