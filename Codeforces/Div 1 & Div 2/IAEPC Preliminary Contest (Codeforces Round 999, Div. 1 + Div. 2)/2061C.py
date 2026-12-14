from collections import defaultdict

MOD = 998244353


def solve():
    n = int(input())
    A = [0] + list(map(int, input().split()))

    f0, f1 = defaultdict(int), defaultdict(int)
    f0[0] = 1
    for i in range(1, n + 1):
        nf0, nf1 = defaultdict(int), defaultdict(int)
        nf0[A[i]] = (f0[A[i]] + f1[A[i]]) % MOD
        nf1[A[i - 1] + 1] = f0[A[i - 1]]
        f0, f1 = nf0, nf1

    ans = 0
    for v in f0.values():
        ans = (ans + v) % MOD
    for v in f1.values():
        ans = (ans + v) % MOD
    print(ans)


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
