#
# @lc app=leetcode id=2075 lang=python3
#
# [2075] Decode the Slanted Ciphertext
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def decodeCiphertext(self, s: str, r: int) -> str:
        c = len(s) // r
        return ''.join(s[j * c + (i + j)] for i in range(c) for j in range(min(r, c - i))).rstrip()
# @lc code=end

