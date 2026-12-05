#
# @lc app=leetcode id=2097 lang=python3
# @lcpr version=30204
#
# [2097] Valid Arrangement of Pairs
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
Eulerian Path
Hierholzer's Algorithm

效能的部分，把 DFS 換成 Stack 會明顯提升，但還是有點吃運氣。
"""
# @lc code=start
class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        g = defaultdict(list)
        diff = defaultdict(int)  # out_deg - in_deg
        for u, v in pairs:
            g[u].append(v)
            diff[u] += 1
            diff[v] -= 1

        # Semi-Eulerian graph: 只有 out_deg - in_deg == 1 的點可以作為起點
        # Eulerian graph: 任何點都可以作為起點
        st = pairs[0][0]
        for u, d in diff.items():
            if d == 1:
                st = u
                break

        path = []

        # def dfs(u):
        #     while g[u]:
        #         v, _ = g[u].pop()
        #         dfs(v)
        #     path.append(u)
        # dfs(st)

        st = [u]
        while st:
            u = st[-1]
            if g[u]:
                v = g[u].pop()
                st.append(v)
            else:
                path.append(st.pop())

        path.reverse()
        return [[a, b] for a, b in pairwise(path)]
# @lc code=end

sol = Solution()
print(sol.validArrangement([[5,1],[4,5],[11,9],[9,4]]))
print(sol.validArrangement([[1,3],[3,2],[2,1]]))
print(sol.validArrangement([[1,2],[1,3],[2,1]]))
print(sol.validArrangement([[8,5],[8,7],[0,8],[0,5],[7,0],[5,0],[0,7],[8,0],[7,8]]))

#
# @lcpr case=start
# [[5,1],[4,5],[11,9],[9,4]]\n
# @lcpr case=end

# @lcpr case=start
# [[1,3],[3,2],[2,1]]\n
# @lcpr case=end

# @lcpr case=start
# [[1,2],[1,3],[2,1]]\n
# @lcpr case=end

#

