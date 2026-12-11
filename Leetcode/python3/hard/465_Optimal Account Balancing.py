#
# @lc app=leetcode id=465 lang=python3
#
# [465] Optimal Account Balancing
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def minTransfers(self, transactions: List[List[int]]) -> int:
        diff = defaultdict(int)
        for x, y, val in transactions:
            diff[x] += val
            diff[y] -= val
        
        A = [val for val in diff.values() if val != 0]
        n = len(A)

        @cache
        def dfs(s: int) -> int:
            if s == 0:
                return 0
            res = diff = 0
            for b in range(n):
                if (s >> b) & 1:
                    res = max(res, dfs(s ^ (1 << b)))
                    diff += A[b]
            return res + (diff == 0)
        
        return n - dfs((1 << n) - 1)
# @lc code=end

