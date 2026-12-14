def solve():
    n, w = map(int, input().split())
    C = list(map(int, input().split()))
    assert len(C) == n

    B = [0] * (2 * w)
    for i, c in enumerate(C, start=1):
        B[i % (2 * w)] += c
    B = B + B

    ans = s = 0
    for r, x in enumerate(B):
        s += x
        if r >= w:
            s -= B[r - w]
        if r >= w - 1:
            ans = max(ans, s)
    print(sum(C) - ans)


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
