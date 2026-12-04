#
# @lc app=leetcode id=3885 lang=python3
#
# [3885] Design Event Manager
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
"""
懶更新堆
"""
# @lc code=start
class EventManager:
    def __init__(self, events: list[list[int]]):
        self.hp = []
        self.mp = defaultdict(lambda: -1)
        for eventId, priority in events:
            self.mp[eventId] = priority
            self.hp.append((-priority, eventId))
        heapify(self.hp)

    def updatePriority(self, eventId: int, newPriority: int) -> None:
        self.mp[eventId] = newPriority
        heappush(self.hp, (-newPriority, eventId))

    def pollHighest(self) -> int:
        hp = self.hp
        while hp:
            priority, event_id = heappop(hp)
            if self.mp[event_id] == -priority:
                del self.mp[event_id]
                return event_id
        return -1


# Your EventManager object will be instantiated and called as such:
# obj = EventManager(events)
# obj.updatePriority(eventId,newPriority)
# param_2 = obj.pollHighest()
# @lc code=end

