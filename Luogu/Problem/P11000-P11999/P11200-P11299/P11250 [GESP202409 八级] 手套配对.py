MAX_N = int(1e3 + 5)
MOD = int(1e9 + 7)

"""1. 組合數學"""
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


def solve1():
    n, m, k = map(int, input().split())
    ans = comb(n, k) * comb(n - k, m - 2 * k) * pow(2, m - 2 * k, MOD) % MOD
    print(ans)


"""2. 動態規劃"""
# f[i][j] 表示從前從 i 對手套中選出 j 對完整手套的方案數
# g[i][j] 表示從前從 i 對手套中選出 j 對不成對手套的方案數
f = [[0] * (i + 2) for i in range(MAX_N + 1)]
g = [[0] * (i + 2) for i in range(MAX_N + 1)]

for i in range(MAX_N + 1):
    f[i][0] = g[i][0] = 1

for i in range(1, MAX_N + 1):
    for j in range(1, i + 1):
        f[i][j] = (f[i - 1][j] + f[i - 1][j - 1]) % MOD
        g[i][j] = (g[i - 1][j] + 2 * g[i - 1][j - 1]) % MOD


def solve2():
    n, m, k = map(int, input().split())
    if not 0 <= m - 2 * k <= n - k:
        print(0)
        return
    print(f[n][k] * g[n - k][m - 2 * k] % MOD)


solve = solve1
# solve = solve2

if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
