from math import inf


def solve():
    n = int(input())

    g = [[] for _ in range(n)]

    for _ in range(n - 1):
        u, v = map(lambda x: int(x) - 1, input().split())
        g[u].append(v)
        g[v].append(u)

    fa = [-1] * n
    order = [0]
    for u in order:
        for v in g[u]:
            if v == fa[u]:
                continue
            fa[v] = u
            order.append(v)

    f = [(0, 0, 0, 0)] * n
    for u in reversed(order):
        off = [0, inf]
        on = [0, inf]

        for v in g[u]:
            if v == fa[u]:
                continue
            g00, g01, g10, g11 = f[v]

            a = min(g00, g01)
            b = min(g10, g11) + 1
            off = [min(off[0] + a, off[1] + b), min(off[1] + a, off[0] + b)]

            a = g00
            b = g10 + 1
            on = [min(on[0] + a, on[1] + b), min(on[1] + a, on[0] + b)]

        f[u] = off[1], on[0], off[0], on[1]

    f00, f01, _, _ = f[0]

    print(min(f00, f01))


if __name__ == "__main__":
    solve()
