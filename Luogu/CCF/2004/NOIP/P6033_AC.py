import sys


def solve():
    MX = 100001
    cnt = [0] * MX
    buf = sys.stdin.buffer

    line = buf.readline()
    if not line:
        return
    n = int(line)

    # 手寫位元組快讀（PyPy 3 JIT 可編譯為原生迴圈，零 split/int 物件開銷）
    x = 0
    in_num = False
    while True:
        chunk = buf.read(1 << 20)
        if not chunk:
            if in_num:
                cnt[x] += 1
            break
        for b in chunk:
            if b > 32:
                x = x * 10 + (b - 48)
                in_num = True
            elif in_num:
                cnt[x] += 1
                x = 0
                in_num = False

    q2_v = []
    q2_c = []
    q2_len = 0
    h = 0
    i = 1
    rem = n
    ans = 0

    while rem > 1:
        while i < MX and cnt[i] == 0:
            i += 1
        if i < MX and (h >= q2_len or i <= q2_v[h]):
            v = i
            c = cnt[i]
            cnt[i] = 0
        else:
            v = q2_v[h]
            c = q2_c[h]
            h += 1

        if c >= 2:
            pairs = c >> 1
            nv = v << 1
            ans += pairs * nv
            rem -= pairs
            if h < q2_len and q2_v[-1] == nv:
                q2_c[-1] += pairs
            else:
                q2_v.append(nv)
                q2_c.append(pairs)
                q2_len += 1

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
