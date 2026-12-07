#
# @lc app=leetcode id=332 lang=python3
#
# [332] Reconstruct Itinerary
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
正確做法是視為 Eulerian Path，使用 Hierholzer's Algorithm

但 2024 年以前的評論區都是回溯 + 剪枝的錯誤做法，在增加了測資之後，這種做法會 TLE。
僅保留作為參考，紀念當年青澀的自己。
"""


class Solution0:  # 複雜度錯誤的寫法，僅作為參考保留
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        n = len(tickets)
        g = defaultdict(list)
        for eid, (u, v) in enumerate(tickets):
            g[u].append((v, eid))
        for u in g:
            g[u].sort()  # 先排序，這樣一旦找到第一個可行路徑，一定是字母排序最小的

        ok = False
        path = ["JFK"]
        vis = set()

        def dfs(i: int) -> None:
            if len(path) == n + 1:
                nonlocal ok
                ok = True
                return
            for v, eid in g[path[i]]:
                if eid in vis:
                    continue
                vis.add(eid)
                path.append(v)
                dfs(i + 1)
                if ok:  # 如果已經找到一個可行路徑，就不用再找了
                    return
                path.pop()
                vis.remove(eid)

        dfs(0)
        return path


# @lc code=start
class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        g = defaultdict(list)
        for u, v in tickets:
            g[u].append(v)

        for u in g:
            # 如果使用排序 + list.pop()，需要把先貪心的點放在後面，刪除時才能做到 O(1)
            # g[u].sort(reverse=True)
            heapify(g[u])

        def dfs(u):
            while g[u]:
                # v = g[u].pop()  # 不要用 pop(0) ！
                v = heappop(g[u])
                dfs(v)
            path.append(u)

        path = []
        dfs("JFK")
        path.reverse()
        return path
# @lc code=end

