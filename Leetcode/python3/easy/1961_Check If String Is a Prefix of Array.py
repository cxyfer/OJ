#
# @lc app=leetcode id=1961 lang=python3
#
# [1961] Check If String Is a Prefix of Array
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(s)
        ln = 0
        for i, word in enumerate(words, 1):
            ln += len(word)
            if ln >= n:
                return ''.join(words[:i]) == s if ln == n else False
        return False
# @lc code=end

