#
# @lc app=leetcode id=133 lang=python3
#
# [133] Clone Graph
#


# @lcpr-template-start
from tkinter import NO

from preImport import *
# @lcpr-template-end
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
# @lc code=start
from typing import Optional


class Solution:
    def cloneGraph(self, node: Optional["Node"]) -> Optional["Node"]:
        if node is None:
            return None

        ans = Node(node.val)
        mp = {node: ans}

        def dfs(u: Node):
            for v in u.neighbors:
                if v not in mp:
                    mp[v] = Node(v.val)
                    dfs(v)
                mp[u].neighbors.append(mp[v])

        dfs(node)
        return ans
# @lc code=end

