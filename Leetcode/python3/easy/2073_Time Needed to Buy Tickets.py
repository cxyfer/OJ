#
# @lc app=leetcode id=2073 lang=python3
#
# [2073] Time Needed to Buy Tickets
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        target = tickets[k]
        return sum(min(t, target if i <= k else (target - 1)) for i, t in enumerate(tickets))
# @lc code=end

sol = Solution()
print(sol.timeRequiredToBuy([84, 49, 5, 24, 70, 77, 87, 8], 3))  # 154