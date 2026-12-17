from functools import cache
from math import inf


def solve():
    n, st = map(int, input().split())
    pos = [0] * (n + 1)
    s = [0] * (n + 1)
    for i in range(1, n + 1):
        p, w = map(int, input().split())
        pos[i] = p
        s[i] = s[i - 1] + w

    def calc(i: int, j: int, l: int, r: int) -> int:
        return (pos[j] - pos[i]) * (s[l] + s[n] - s[r - 1])

    @cache
    def dfs(i: int, j: int, end: int) -> int:
        if i == st and j == st:
            return 0
        if i > st or j < st:
            return inf
        if end == 0:
            return min(
                dfs(i + 1, j, 0) + calc(i, i + 1, i, j + 1),
                dfs(i + 1, j, 1) + calc(i, j, i, j + 1),
            )
        else:
            return min(
                dfs(i, j - 1, 0) + calc(i, j, i - 1, j),
                dfs(i, j - 1, 1) + calc(j - 1, j, i - 1, j),
            )

    print(min(dfs(1, n, 0), dfs(1, n, 1)))


if __name__ == "__main__":
    solve()
