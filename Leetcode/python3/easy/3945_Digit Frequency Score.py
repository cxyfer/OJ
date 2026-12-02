#
# @lc app=leetcode id=3945 lang=python3
#
# [3945] Digit Frequency Score
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution1:
    def digitFrequencyScore(self, n: int) -> int:
        freq = [0] * 10
        while n:
            n, d = divmod(n, 10)
            freq[d] += 1
        return sum(d * c for d, c in enumerate(freq))


class Solution2:
    def digitFrequencyScore(self, n: int) -> int:
        ans = 0
        while n:
            n, d = divmod(n, 10)
            ans += d
        return ans


# Solution = Solution1
Solution = Solution2
# @lc code=end

