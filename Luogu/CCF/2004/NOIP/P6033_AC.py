import sys


def solve():
    MX = 100001
    cnt = [0] * MX  # 計數排序陣列，同時直接當作 q1 使用（a_i <= 10^5）
    buf = sys.stdin.buffer

    line = buf.readline()
    if not line:
        return
    n = int(line)

    # 手寫位元組快讀（PyPy 3 JIT 可編譯為原生迴圈，零 split/int 物件開銷）
    x = 0
    in_num = False
    while True:
        chunk = buf.read(1 << 20)  # 每次讀取 1 MB 原始位元組
        if not chunk:
            if in_num:
                cnt[x] += 1  # 處理結尾無換行符時的最後一個數字
            break
        for b in chunk:
            if b > 32:  # 非空白字元（'0'~'9'，ASCII 48~57）
                x = x * 10 + (b - 48)
                in_num = True
            elif in_num:  # 遇到空白字元（<= 32），結束目前數字並計數
                cnt[x] += 1
                x = 0
                in_num = False

    # q2 以 (值, 數量) 壓縮儲存（RLE），用手動隊首指標 h 維護以取代 deque
    q2_v = []  # 合併後果子堆的數值（單調遞增）
    q2_c = []  # 對應數值的堆數
    q2_len = 0
    h = 0  # q2 的隊首指標
    i = 1  # q1（cnt）目前掃描到的最小數值指標
    rem = n  # 尚未合併完的總堆數
    ans = 0

    while rem > 1:
        # 推進 q1 指標，跳過數量為 0 的數值
        while i < MX and cnt[i] == 0:
            i += 1

        # 取出全域最小值的整組 (v, c)：比較 q1 隊首 i 與 q2 隊首 q2_v[h]
        if i < MX and (h >= q2_len or i <= q2_v[h]):
            v = i
            c = cnt[i]
            cnt[i] = 0
        else:
            v = q2_v[h]
            c = q2_c[h]
            h += 1

        # 批次合併：同值 c 堆兩兩配對，直接產生 c // 2 堆 2v
        if c >= 2:
            pairs = c >> 1
            nv = v << 1
            ans += pairs * nv
            rem -= pairs
            # 若與 q2 隊尾同值則直接累加數量，否則新增一筆
            if h < q2_len and q2_v[-1] == nv:
                q2_c[-1] += pairs
            else:
                q2_v.append(nv)
                q2_c.append(pairs)
                q2_len += 1

        # 若 c 為奇數，落單的 1 堆 v 必須與下一個全域最小值 u 合併
        if c & 1:
            while i < MX and cnt[i] == 0:
                i += 1
            if i < MX and (h >= q2_len or i <= q2_v[h]):
                u = i
                cnt[i] -= 1
            else:
                u = q2_v[h]
                q2_c[h] -= 1
                if q2_c[h] == 0:
                    h += 1
            nv = v + u
            ans += nv
            rem -= 1
            if h < q2_len and q2_v[-1] == nv:
                q2_c[-1] += 1
            else:
                q2_v.append(nv)
                q2_c.append(1)
                q2_len += 1

    print(ans)


if __name__ == "__main__":
    solve()
