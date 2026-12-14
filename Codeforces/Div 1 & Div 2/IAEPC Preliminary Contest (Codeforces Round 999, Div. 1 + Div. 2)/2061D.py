from heapq import *
from math import *


def solve():
    n, m = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    assert len(A) == n and len(B) == m

    if sum(A) != sum(B):
        print("No")
        return

    A.sort(reverse=True)

    hp = [-b for b in B]
    heapify(hp)

    for a in A:
        if not hp:
            print("No")
            break
        x = -heappop(hp)
        while x > a:
            y = ceil(x / 2)
            z = floor(x / 2)
            heappush(hp, -y)
            heappush(hp, -z)
            x = -heappop(hp)

        if x < a:
            print("No")
            break
    else:
        print("Yes" if len(hp) == 0 else "No")


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
