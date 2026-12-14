#
# @lc app=leetcode id=2088 lang=python3
#
# [2088] Count Fertile Pyramids in a Land
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution1a:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def solve(grid: list[list[int]]):
            @cache
            def dfs(i: int, j: int) -> int:
                if i >= m or j < 0 or j >= n:
                    return 0
                if grid[i][j] == 0:
                    return 0
                return min(dfs(i + 1, j - 1), dfs(i + 1, j), dfs(i + 1, j + 1)) + 1

            return sum(max(dfs(i, j) - 1, 0) for i in range(m) for j in range(n))

        return solve(grid) + solve(grid[::-1])


class Solution1b:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def solve(grid: list[list[int]]):
            f = [[0] * (n + 2) for _ in range(m + 1)]
            ans = 0
            for i in range(m - 1, -1, -1):
                for j, val in enumerate(grid[i], start=1):
                    if val == 0:
                        continue
                    f[i][j] = min(f[i + 1][j], f[i + 1][j - 1], f[i + 1][j + 1]) + 1
                    ans += f[i][j] - 1
            return ans

        return solve(grid) + solve(grid[::-1])


class Solution1c:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def solve(grid: list[list[int]]):
            f = [0] * (n + 2)
            ans = 0
            for i in range(m - 1, -1, -1):
                nf = [0] * (n + 2)
                for j, val in enumerate(grid[i], start=1):
                    if val == 0:
                        continue
                    nf[j] = min(f[j], f[j - 1], f[j + 1]) + 1
                    ans += nf[j] - 1
                f = nf
            return ans

        return solve(grid) + solve(grid[::-1])


class Solution1d:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def solve(grid: list[list[int]]):
            f = [0] * (n + 2)
            ans = 0
            for i in range(m - 1, -1, -1):
                pre = 0  # f[i - 1]
                for j, val in enumerate(grid[i], start=1):
                    if val == 0:
                        pre, f[j] = f[j], 0
                    else:
                        pre, f[j] = f[j], min(f[j], pre, f[j + 1]) + 1
                        ans += f[j] - 1
            return ans

        return solve(grid) + solve(grid[::-1])


# Solution = Solution1a
# Solution = Solution1b
# Solution = Solution1c
Solution = Solution1d
# @lc code=end

sol = Solution()
print(sol.countPyramids([[0,1,1,0],[1,1,1,1]]))  # 2
print(sol.countPyramids([[0,1,1],[1,1,1],[1,0,1],[1,1,1]]))  # 1

