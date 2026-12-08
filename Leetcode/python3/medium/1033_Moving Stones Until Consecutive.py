#
# @lc app=leetcode id=1033 lang=python3
#
# [1033] Moving Stones Until Consecutive
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def numMovesStones(self, a: int, b: int, c: int) -> list[int]:
        a, b, c = sorted((a, b, c))
        ans = [2, c - a - 2]
        if b - a == 1 and c - b == 1:
            ans[0] = 0
        elif b - a <= 2 or c - b <= 2:
            ans[0] = 1
        return ans
# @lc code=end

sol = Solution()
print(sol.numMovesStones(1, 2, 5))  # [1, 2]
print(sol.numMovesStones(4, 3, 2))  # [0, 0]
print(sol.numMovesStones(3, 5, 1))  # [1, 2]