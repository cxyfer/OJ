#
# @lc app=leetcode id=2086 lang=python3
#
# [2086] Minimum Number of Food Buckets to Feed the Hamsters
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        ans = 0
        i = 0
        while i < n:
            ch = hamsters[i]
            if ch == 'H':
                if i < n - 1 and hamsters[i + 1] == ".":
                    ans += 1
                    i += 3  # [i, i+1, i+2]
                    continue
                elif i > 0 and hamsters[i - 1] == ".":
                    ans += 1
                else:
                    return -1
            i += 1
        return ans
# @lc code=end

