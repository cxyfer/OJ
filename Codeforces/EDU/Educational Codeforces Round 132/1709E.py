import sys

sys.setrecursionlimit(int(3e5))


def solve():
    n = int(input())
    A = list(map(int, input().split()))

    g = [[] for _ in range(n)]
    for _ in range(n - 1):
        u, v = map(lambda x: int(x) - 1, input().split())
        g[u].append(v)
        g[v].append(u)

    ans = 0

    def dfs(u: int, fa: int, val: int) -> set:
        val ^= A[u]
        f = {val}
        flag = False
        for v in g[u]:
            if v == fa:
                continue
            nf = dfs(v, u, val)

            if flag:
                continue

            if len(f) < len(nf):
                f, nf = nf, f
            for y in nf:
                if y ^ A[u] in f:
                    nonlocal ans
                    ans += 1
                    flag = True
                    f.clear()
                    break
            else:
                f.update(nf)
        return f

    dfs(0, -1, 0)
    print(ans)


if __name__ == "__main__":
    solve()
