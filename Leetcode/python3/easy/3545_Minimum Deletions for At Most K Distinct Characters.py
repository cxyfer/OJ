#
# @lc app=leetcode id=3545 lang=python3
#
# [3545] Minimum Deletions for At Most K Distinct Characters
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        cnt = Counter(s)
        return len(s) - sum(v for _, v in cnt.most_common(k))
# @lc code=end

