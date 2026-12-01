#
# @lc app=leetcode id=3976 lang=python3
#
# [3976] Maximum Subarray Sum After Multiplier
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def maxSubarraySum(self, nums: List[int], k: int) -> int:
        def solve(func) -> int:
            ans = -inf
            f = [-inf] * 3
            for x in nums:
                y = func(x)

                nf = [-inf] * 3
                nf[0] = max(f[0] + x, x)
                nf[1] = max(f[0] + y, f[1] + y, y)
                nf[2] = max(f[1] + x, f[2] + x)
                f = nf

                ans = max(ans, max(f[1], f[2]))
            return ans

        func1 = lambda x: x * k
        func2 = lambda x: floor(x / k) if x >= 0 else ceil(x / k)

        return max(solve(func1), solve(func2))
# @lc code=end

sol = Solution()
print(sol.maxSubarraySum([2, -1, -1, 2, -1, -1, 2], 2)) # 5
