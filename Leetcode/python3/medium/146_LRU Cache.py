#
# @lc app=leetcode id=146 lang=python3
#
# [146] LRU Cache
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
Double Linked List + Hashmap
"""
# @lc code=start
class Node:
    __slots__ = ["key", "val", "prev", "next"]

    def __init__(self, key: int = 0, val: int = 0, prev=None, next=None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next


class LRUCache1:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = defaultdict(Node)
        # dummy.next is head, dummy.prev is tail
        self.dummy = Node()
        self.dummy.prev = self.dummy.next = self.dummy

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.moveToHead(node)
        return node.val

    def put(self, key: int, val: int):
        if key in self.cache:
            node = self.cache[key]
            node.val = val
            self.moveToHead(node)
            return
        elif len(self.cache) >= self.cap:
            self.removeLast()
        node = self.cache[key] = Node(key=key, val=val)
        self.addToHead(node)

    def addToHead(self, node: Node) -> None:
        node.prev = self.dummy
        node.next = self.dummy.next
        self.dummy.next.prev = node
        self.dummy.next = node

    def moveToHead(self, node: Node):
        self.remove(node)
        self.addToHead(node)

    def remove(self, node: Node) -> None:  # 刪除節點
        node.prev.next = node.next
        node.next.prev = node.prev

    def removeLast(self) -> None:  # 刪除 list 的最後一個節點
        node = self.dummy.prev
        self.remove(node)
        del self.cache[node.key]


class LRUCache2:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
        elif len(self.cache) >= self.cap:
            self.cache.popitem(last=False)
        self.cache[key] = value


class LRUCache3:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.ts = 0  # timestamp
        self.mp = {}  # key -> [val, ts]
        self.sl = SortedList(key=lambda x: x[1])  # (key, ts)

    def get(self, key: int) -> int:
        if key not in self.mp:
            return -1
        val, old_ts = self.mp[key]
        self.sl.remove((key, old_ts))
        self.ts += 1
        self.mp[key][1] = self.ts
        self.sl.add((key, self.ts))
        return val

    def put(self, key: int, value: int) -> None:
        self.ts += 1
        if key in self.mp:
            _, old_ts = self.mp[key]
            self.sl.remove((key, old_ts))
        elif len(self.mp) >= self.cap:
            old_key, _ = self.sl.pop(0)
            del self.mp[old_key]
        self.mp[key] = [value, self.ts]
        self.sl.add((key, self.ts))


LRUCache = LRUCache1
# LRUCache = LRUCache2
# LRUCache = LRUCache3
# @lc code=end

obj = LRUCache(2)
obj.put(1, 1)
obj.put(2, 2)
print(obj.get(1))
obj.put(3, 3)
print(obj.get(2))
obj.put(4, 4)
