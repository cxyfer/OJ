from heapq import heappush, heappop
from collections import defaultdict


def solve():
    n = int(input())
    mp = defaultdict(list)
    for _ in range(n):
        d, p = map(int, input().split())
        mp[d].append(p)

    ans = 0
    hp = []
    for d, ps in sorted(mp.items()):
        for p in ps:
            heappush(hp, p)
            ans += p
            if len(hp) > d:
                ans -= heappop(hp)
    print(ans)


if __name__ == "__main__":
    solve()
