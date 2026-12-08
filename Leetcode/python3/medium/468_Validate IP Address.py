#
# @lc app=leetcode id=468 lang=python3
#
# [468] Validate IP Address
#


# @lcpr-template-start
from preImport import *
# @lcpr-template-end
# @lc code=start
class Solution:
    def validIPAddress(self, queryIP: str) -> str:
        if queryIP.count('.') == 3:
            parts = queryIP.split('.')
            for part in parts:
                if not part.isdigit() or not 0 <= int(part) <= 255 or (part[0] == '0' and len(part) > 1):
                    return "Neither"
            return "IPv4"
        elif queryIP.count(':') == 7:
            parts = queryIP.split(':')
            for part in parts:
                if not (1 <= len(part) <= 4) or not all(ch in '0123456789abcdefABCDEF' for ch in part):
                    return "Neither"
            return "IPv6"
        return "Neither"
# @lc code=end

