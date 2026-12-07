"""
NOIP 2004 提高组 合并果子 加强版
https://www.luogu.com.cn/problem/P6033

Python 需要對記憶體使用做一些優化，否則會超時。
普通做法見 C++ 版本
"""

import sys


def solve():
    MX = 100001
    MASK = (1 << 32) - 1  # 低 32 位遮罩
    cnt = [0] * MX  # 計數排序陣列，同時直接當作 q1 使用

    buf = sys.stdin.buffer

    n = int(buf.readline())
    x = 0
    in_num = False
    while True:
        chunk = buf.read(1 << 20)  # 每次讀取 1 MB 原始位元組
        if not chunk:
            if in_num:  # 處理結尾無換行符時的最後一個數字
                cnt[x] += 1
            break
        for b in chunk:
            if b > 32:  # 非空白字元（'0'~'9'，ASCII 48~57）
                x = x * 10 + (b - 48)
                in_num = True
            elif in_num:  # 遇到空白字元（<= 32），結束目前數字
                cnt[x] += 1
                x = 0
                in_num = False

    ans = 0
    rem = n  # 尚未合併完的總堆數
    i = 1  # q1（cnt）目前掃描到的最小數值指標
    # q2 以單一整數壓縮儲存 (v << 32) | c
    q2 = []
    q2_len = 0
    h = 0  # q2 的隊首指標

    def push_q2(v, c):
        nonlocal q2_len
        if h < q2_len and (q2[-1] >> 32) == v:
            q2[-1] += c
        else:
            q2.append((v << 32) | c)
            q2_len += 1

    while rem > 1:
        while i < MX and cnt[i] == 0:  # 跳過 q1 中數量為 0 的數值
            i += 1

        # 取出全域最小值的整組 (x, c)
        if i < MX and (h >= q2_len or i <= (q2[h] >> 32)):
            x = i
            c = cnt[i]
            cnt[i] = 0
        else:
            x = q2[h] >> 32
            c = q2[h] & MASK
            h += 1

        # 批次合併：同值 c 堆兩兩配對，直接產生 c // 2 堆 2x
        if c >= 2:
            k = c >> 1
            ans += k * (x << 1)
            rem -= k
            push_q2(x << 1, k)

        # 若 c 為奇數，落單的 1 堆 v 必須與下一個全域最小值 y 合併
        if c & 1:
            while i < MX and cnt[i] == 0:
                i += 1
            if i < MX and (h >= q2_len or i <= (q2[h] >> 32)):
                y = i
                cnt[i] -= 1
            else:
                y = q2[h] >> 32
                q2[h] -= 1
                if (q2[h] & MASK) == 0:
                    h += 1
            ans += x + y
            rem -= 1
            push_q2(x + y, 1)

    print(ans)


if __name__ == "__main__":
    solve()
