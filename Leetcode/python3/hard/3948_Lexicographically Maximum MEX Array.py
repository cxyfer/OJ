#
# @lc app=leetcode id=3948 lang=python3
#
# [3948] Lexicographically Maximum MEX Array
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def maximumMEX(self, nums: list[int]) -> list[int]:
        n = len(nums)
        pos = [deque() for _ in range(n + 1)]
        for i, x in enumerate(nums):
            if x <= n:
                pos[x].append(i)

        ans = []
        i = 0
        while i < n:
            st = i
            mex = 0
            while True:
                q = pos[mex]
                while q and q[0] < st:
                    q.popleft()
                if not q:
                    break
                i = max(i, q[0])
                mex += 1
            ans.append(mex)
            i += 1
        return ans
# @lc code=end

