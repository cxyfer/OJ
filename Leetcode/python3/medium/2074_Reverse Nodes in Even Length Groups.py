#
# @lc app=leetcode id=2074 lang=python3
#
# [2074] Reverse Nodes in Even Length Groups
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
Similar:
- 25. Reverse Nodes in k-Group
- 206. Reverse Linked List
"""
# @lc code=start
class Solution:
    def reverseEvenLengthGroups(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # 可以見 206. Reverse Linked List 的反轉方式
        # 但這裡需要返回反轉後的 tail，而非 head
        def reverse1(last: ListNode, start: ListNode, length: int) -> ListNode:
            """Two pointers"""
            prev, curr = None, start
            for _ in range(length):
                curr.next, prev, curr = prev, curr, curr.next
            last.next = prev
            start.next = curr
            return start

        def reverse2(last: ListNode, curr: ListNode, length: int) -> ListNode:
            """Head insertion"""
            for _ in range(length - 1):
                last.next, curr.next.next, curr.next = curr.next, last.next, curr.next.next
            return curr

        sz = 0
        prev_tail = None  # 上一組的結尾
        node = head
        while node:
            sz += 1
            ln = 0
            curr_head, curr_tail = node, None  # 這一組的開頭和結尾
            while ln < sz and node:
                ln += 1
                curr_tail = node
                node = node.next

            if ln & 1 == 0:
                prev_tail = reverse1(prev_tail, curr_head, ln)
            else:
                prev_tail = curr_tail

        return head
# @lc code=end

