from bisect import bisect_left


def solve():
    n, q = map(int, input().split())
    A = list(map(int, input().split()))
    assert len(A) == n

    A.sort()
    B = [x - i for i, x in enumerate(A, start=1)]
    for _ in range(q):
        x, y = map(int, input().split())
        y += (x - 1) - bisect_left(A, x)
        print(y + bisect_left(B, y))


if __name__ == "__main__":
    solve()
