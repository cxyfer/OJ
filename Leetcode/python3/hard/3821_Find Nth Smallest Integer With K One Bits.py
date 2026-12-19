#
# @lc app=leetcode id=3821 lang=python3
#
# [3821] Find Nth Smallest Integer With K One Bits
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def nthSmallest(self, n: int, k: int) -> int:
        ans = 0
        for i in range(49, -1, -1):
            c = comb(i, k)
            if n > c:
                ans |= 1 << i
                k -= 1
                if k == 0:  # 後續的位數都為 0，直接結束
                    break
                n -= c
        return ans
# @lc code=end

