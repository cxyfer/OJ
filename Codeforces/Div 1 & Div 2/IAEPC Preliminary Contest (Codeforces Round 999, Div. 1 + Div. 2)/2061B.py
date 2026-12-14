from collections import defaultdict


def solve():
    n = int(input())
    A = list(map(int, input().split()))
    assert len(A) == n

    cnt = defaultdict(int)
    for a in A:
        cnt[str(a)] += 1

    ans = []
    x = -1
    for a in cnt:
        if cnt[a] >= 4:
            ans = [a, a, a, a]
            break
        if cnt[a] >= 2:
            if x == -1:
                x = int(a)
            else:
                ans = [x, x, int(a), int(a)]
                break
    if ans:
        print(*sorted(ans))
        return

    if x == -1:
        print(-1)
        return

    cnt[str(x)] -= 2
    if cnt[str(x)] == 0:
        del cnt[str(x)]
    keys = sorted(map(int, cnt.keys()))
    left = 0
    for right, k in enumerate(keys):
        while left < right and keys[left] + 2 * x <= k:
            left += 1
        if left < right and keys[left] + 2 * x > k:
            ans = [x, x, keys[left], k]
            break
    if ans:
        print(*sorted(ans))
    else:
        print(-1)


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
