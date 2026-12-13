"""
矩陣總和 = sum(A) * sum(B)
每次操作，等同於減去 A[r] * sum(B) + sum(A) * B[c] - A[r] * B[c]
化簡或將其視為減去 r 和 c 的新矩陣，可以得到新的矩陣總和 = (sum(A) - A[r]) * (sum(B) - B[c])
給定 x ，要求判斷是否存在 (r, c) 使得 x = (sum(A) - A[r]) * (sum(B) - B[c])
令 u = sum(A) - A[r], v = sum(B) - B[c]，
則可以枚舉 x 的所有因數對 (u, v)，判斷是否存在 A[r] = sum(A) - u 且 B[c] = sum(B) - v
"""

import math

MAX_V = int(2e5) + 1


def solve():
    n, m, q = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    assert len(A) == n and len(B) == m

    sum_a, sum_b = sum(A), sum(B)
    vis_a = [False] * (2 * MAX_V + 1)
    vis_b = [False] * (2 * MAX_V + 1)
    for r in range(n):
        vis_a[A[r]] = True
    for c in range(m):
        vis_b[B[c]] = True

    for _ in range(q):
        x = int(input())
        if x == 0:
            print("YES" if abs(sum_a) <= MAX_V and vis_a[sum_a] or abs(sum_b) <= MAX_V and vis_b[sum_b] else "NO")
        else:
            abs_x = abs(x)
            ok = False
            for i in range(1, math.isqrt(abs_x) + 1):
                if abs_x % i != 0:
                    continue
                for u in (i, -i, x // i, -x // i):
                    v = x // u
                    if abs(sum_a - u) <= MAX_V and vis_a[sum_a - u] and abs(sum_b - v) <= MAX_V and vis_b[sum_b - v]:
                        print("YES")
                        ok = True
                        break
                if ok:
                    break
            else:
                print("NO")


if __name__ == "__main__":
    solve()
