#
# @lc app=leetcode id=206 lang=python3
#
# [206] Reverse Linked List
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
1. Recursive
2. Two pointers: prev, curr
3. 頭插法
   固定原本的 head，將後面的節點依序插入到最前面 (dummy.next)
"""
# @lc code=start
class Solution1:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        last = self.reverseList(head.next)
        head.next.next = head
        head.next = None
        return last


class Solution2:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev, curr = None, head
        while curr:
            # curr.next, prev, curr = prev, curr, curr.next
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        return prev


class Solution3:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(next=head)
        curr = head
        while curr and curr.next:
            dummy.next, curr.next.next, curr.next = curr.next, dummy.next, curr.next.next
        return dummy.next


# Solution = Solution1
# Solution = Solution2
Solution = Solution3
# @lc code=end

