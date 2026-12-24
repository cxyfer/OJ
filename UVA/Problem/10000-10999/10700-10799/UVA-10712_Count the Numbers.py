"""
UVA-10712 Count the Numbers

題目敘述錯誤，應該是 substring 而不是 subsequence，
可以見樣例 3，如果為 subsequence 的話，應該有 17, 107, 117, 127, 137, 147 共 6 個，然而樣例輸出為 2 ，因此應該是 substring ，僅有 17, 117 被計入。

對於 subsequence 只需維護當前已匹配的前綴長度；對於 substring 則需透過 KMP 預處理失配位置以進行狀態轉移。

基本上就是 1397. Find All Good Strings
"""

from functools import lru_cache

cache = lru_cache(maxsize=None)


def solve(l: int, r: int, t: int) -> int:
    t = list(map(int, str(t)))

    # KMP
    m = len(t)
    pi = [0] * m
    ln = 0
    for i in range(1, m):
        while ln and t[i] != t[ln]:
            ln = pi[ln - 1]
        if t[i] == t[ln]:
            ln += 1
        pi[i] = ln

    # 數位 DP
    n = len(str(r))
    diff = n - len(str(l))
    high = list(map(int, str(r)))
    low = list(map(int, str(l).zfill(n)))  # 補前導零，使 low 和 high 對齊

    @cache
    def dfs(i: int, ln: int, limit_low: bool, limit_high: bool) -> int:
        if i == n:
            return 1 if ln == len(t) else 0

        # 第 i 個數位可以從 lo 枚舉到 hi
        # 如果對數位還有其它約束，應該只在下面的 for 迴圈做限制，不應修改 lo 或 hi
        st = lo = low[i] if limit_low else 0
        hi = high[i] if limit_high else 9

        res = 0
        if i < diff and limit_low:
            res += dfs(i + 1, 0, True, False)  # 前導 0
            st = 1
        for d in range(st, hi + 1):
            if ln == len(t):
                res += dfs(i + 1, ln, limit_low and d == lo, limit_high and d == hi)
            else:
                j = ln
                while j and d != t[j]:
                    j = pi[j - 1]
                if d == t[j]:
                    j += 1
                res += dfs(i + 1, j, limit_low and d == lo, limit_high and d == hi)
        return res

    return dfs(0, 0, True, True)


if __name__ == "__main__":
    while True:
        l, r, t = map(int, input().split())
        if l == r == t == -1:
            break
        print(solve(l, r, t))
