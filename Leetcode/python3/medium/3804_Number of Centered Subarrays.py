#
# @lc app=leetcode id=3804 lang=python3
#
# [3804] Number of Centered Subarrays
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def centeredSubarrays(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            st = set()
            s = 0
            for j in range(i, n):
                x = nums[j]
                s += x
                st.add(x)
                ans += s in st
        return ans
# @lc code=end

