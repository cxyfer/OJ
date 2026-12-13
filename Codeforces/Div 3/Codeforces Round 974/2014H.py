from itertools import accumulate
from operator import xor
from collections import defaultdict
from random import getrandbits


def solve():
    n, q = map(int, input().split())
    A = list(map(int, input().split()))
    assert len(A) == n

    # 隨機化
    mp = defaultdict(lambda: getrandbits(64))
    H = [mp[x] for x in A]

    pre = list(accumulate(H, func=xor, initial=0))
    for _ in range(q):
        l, r = map(int, input().split())
        print("YES" if (pre[r] ^ pre[l - 1]) == 0 else "NO")


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
