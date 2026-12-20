MAX_N = int(2e5 + 5)
MOD = 998244353

fact = [1] * (MAX_N + 1)
for i in range(2, MAX_N + 1):
    fact[i] = fact[i - 1] * i % MOD
invf = [1] * (MAX_N + 1)
invf[-1] = pow(fact[-1], -1, MOD)
for i in range(MAX_N, 0, -1):
    invf[i - 1] = invf[i] * i % MOD


def comb(n, k):
    if k < 0 or k > n:
        return 0
    return fact[n] * invf[k] % MOD * invf[n - k] % MOD


def solve():
    n, m, k = map(int, input().split())

    ans = 0
    for i in range(k + 1):
        # 先從 n - 1 個 pair 中選出 i 個 pair
        # 此時可以視為剩下 n - i 個元素，填上 m 個顏色，且相鄰元素不能相同
        ans += comb(n - 1, i) * m * pow(m - 1, n - i - 1, MOD) % MOD
        ans %= MOD
    print(ans)


if __name__ == "__main__":
    solve()
