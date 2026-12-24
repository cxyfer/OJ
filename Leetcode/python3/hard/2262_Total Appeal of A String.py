#
# @lc app=leetcode id=2262 lang=python3
#
# [2262] Total Appeal of A String
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
1. 貢獻法

Similar:
- 907. Sum of Subarray Minimums

2. 動態規劃
"""
# @lc code=start
class Solution1:
    def appealSum(self, s: str) -> int:
        n = len(s)
        ans = 0
        last = [-1] * 26
        for i, ch in enumerate(s):
            c = ord(ch) - ord("a")
            ans += (i - last[c]) * (n - i)
            last[c] = i
        return ans


class Solution2:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        ans = f = 0
        for i, ch in enumerate(s):
            c = ord(ch) - ord("a")
            f += i - last[c]
            ans += f
            last[c] = i
        return ans


# Solution = Solution1
Solution = Solution2
# @lc code=end

