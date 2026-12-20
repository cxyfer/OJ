from collections import defaultdict
from math import isqrt

MOD = int(1e9 + 7)


def solve():
    n, m = map(int, input().split())

    # 對 m 做質因數分解，計算每個質數的指數 e_p
    cnt = defaultdict(int)
    for p in range(2, isqrt(m) + 1):
        while m % p == 0:
            cnt[p] += 1
            m //= p
    if m > 1:
        cnt[m] += 1

    # 只需要計算到 max(e_p) 的階乘和乘法反元素(逆元)
    lim = max(cnt.values(), default=0)  # 處理 m=1 的情況
    fact = 1
    for i in range(2, lim + 1):
        fact = fact * i % MOD
    invf = [1] * (lim + 1)
    invf[-1] = pow(fact, -1, MOD)
    for i in range(lim, 0, -1):
        invf[i - 1] = invf[i] * i % MOD

    def comb(n: int, k: int) -> int:
        if k < 0 or k > n:
            return 0
        res = invf[k]
        for i in range(k):
            res = res * (n - i) % MOD
        return res

    ans = 1
    for p, e in cnt.items():
        # 對於每個質數 p，將其指數 e 分配給 n 個數字
        # H(n, e) = C(n + e - 1, e)
        ans = ans * comb(n + e - 1, e) % MOD
    print(ans)


if __name__ == "__main__":
    solve()
