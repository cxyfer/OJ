MOD = int(1e9 + 7)


def solve():
    n, a, b = map(int, input().split())

    lim = max(a, b)
    fact = 1
    for i in range(2, lim + 1):
        fact = fact * i % MOD
    invf = [1] * (lim + 1)
    invf[-1] = pow(fact, -1, MOD)
    for i in range(lim, 0, -1):
        invf[i - 1] = invf[i] * i % MOD

    # a, b <= 2e5
    def comb(n: int, k: int) -> int:
        if k < 0 or k > n:
            return 0
        res = invf[k]
        for i in range(k):
            res = res * (n - i) % MOD
        return res

    ans = (pow(2, n, MOD) - comb(n, a) - comb(n, b) - 1) % MOD
    print(ans)


if __name__ == "__main__":
    solve()
