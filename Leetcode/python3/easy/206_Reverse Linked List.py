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

個人是認為方法 2 最直觀，方法 3 單看程式碼有點難懂，但其實也是一個很直觀的做法。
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
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev


class Solution3:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(next=head)
        curr = head
        while curr and curr.next:
            # 把 nxt 拔出來，接到目前串列的最前面
            # dummy.next, curr.next.next, curr.next = curr.next, dummy.next, curr.next.next
            nxt = curr.next
            curr.next = nxt.next
            nxt.next = dummy.next
            dummy.next = nxt
        return dummy.next


# Solution = Solution1
Solution = Solution2
# Solution = Solution3
# @lc code=end

