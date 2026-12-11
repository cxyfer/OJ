#
# @lc app=leetcode id=1087 lang=python3
#
# [1087] Brace Expansion
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def expand(self, s: str) -> list[str]:
        n = len(s)
        ans = [""]
        i = 0
        while i < n:  # 分組循環
            if s[i] == "{":
                options = []
                i += 1
                while s[i] != "}":
                    if s[i] != ",":
                        options.append(s[i])
                    i += 1
                options.sort()
                ans = [pre + opt for pre in ans for opt in options]
            else:
                ans = [pre + s[i] for pre in ans]
            i += 1
        return ans
# @lc code=end

sol = Solution()
print(sol.expand("{a,b}c{d,e}f"))  # ['acdf', 'acef', 'bcdf', 'bcef']
print(sol.expand("abcd"))  # ['abcd']
print(sol.expand("a{b,c}d"))  # ['abd', 'acd']
print(sol.expand("{a,b}{z,x,y}"))  # ['ax', 'ay', 'az', 'bx', 'by', 'bz']



