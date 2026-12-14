"""
答案的區間為 [ceil(n/2), n]
"""


def solve():
    n, m = map(int, input().split())

    q, r = divmod((n + 1) // 2, m)
    ans = q * m if r == 0 else (q + 1) * m
    print(ans if ans <= n else -1)


if __name__ == "__main__":
    solve()
