#
# @lc app=leetcode id=828 lang=python3
#
# [828] Count Unique Characters of All Substrings of a Given String
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
貢獻法

Similar:
- 907. Sum of Subarray Minimums
- 2262. Total Appeal of A String
"""
# @lc code=start
class Solution1:
    def uniqueLetterString(self, s: str) -> int:
        n = len(s)

        pos = defaultdict(list)
        for i, ch in enumerate(s):
            pos[ch].append(i)

        L = [-1] * n
        R = [n] * n
        for _, idxs in pos.items():
            for a, b in pairwise(idxs):
                L[b] = a
                R[a] = b

        ans = 0
        for i in range(n):
            ans += (i - L[i]) * (R[i] - i)
        return ans


class Solution2:  # 方法一空間優化 O(n) -> O(26)
    def uniqueLetterString(self, s: str) -> int:
        n = len(s)

        ans = 0
        last1, last2 = [-1] * 26, [-1] * 26
        for i, ch in enumerate(s):
            c = ord(ch) - ord("A")
            ans += (last1[c] - last2[c]) * (i - last1[c])
            last2[c] = last1[c]
            last1[c] = i

        # 補上最後一段
        for c in range(26):
            ans += (last1[c] - last2[c]) * (n - last1[c])
        return ans


class Solution3:
    def uniqueLetterString(self, s: str) -> int:
        # f[i] 表示以 s[i] 為結尾的子字串中，滿足條件的子字串數量
        ans = f = 0
        last1, last2 = [-1] * 26, [-1] * 26
        for i, ch in enumerate(s):
            c = ord(ch) - ord("A")
            f += i - 2 * last1[c] + last2[c]
            ans += f
            last2[c] = last1[c]
            last1[c] = i
        return ans


# Solution = Solution1
# Solution = Solution2
Solution = Solution3
# @lc code=end

