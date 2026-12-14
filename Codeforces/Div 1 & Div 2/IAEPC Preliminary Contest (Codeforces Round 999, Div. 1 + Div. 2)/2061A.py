"""
s = 0 -> odd -> odd
"""


def solve():
    n = int(input())
    A = list(map(int, input().split()))
    assert len(A) == n

    cnt = [0, 0]
    for a in A:
        cnt[a & 1] += 1
    print(1 + cnt[1] if cnt[0] > 0 else cnt[1] - 1)


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
