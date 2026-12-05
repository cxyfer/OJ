from itertools import pairwise


def solve():
    N, L = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))

    ants = sorted(zip(A, B))
    b0 = ants[0][1]
    Y = [b if b >= b0 else b + L for _, b in ants]

    if any(y1 >= y2 for y1, y2 in pairwise(Y)):
        print("*")
        return

    D = [y - a for (a, _), y in zip(ants, Y)]
    mn, mx = min(D), max(D)
    ans = min(max(abs(mn + c * L), abs(mx + c * L)) for c in (-1, 0, 1))
    print(ans)


if __name__ == "__main__":
    solve()
