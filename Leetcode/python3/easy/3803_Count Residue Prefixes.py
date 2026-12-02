#
# @lc app=leetcode id=3803 lang=python3
#
# [3803] Count Residue Prefixes
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def residuePrefixes(self, s: str) -> int:
        ans = 0
        st = set()
        for i, c in enumerate(s, start=1):
            st.add(c)
            if len(st) >= 3:  # Pruning
                break
            ans += i % 3 == len(st)
        return ans
# @lc code=end

