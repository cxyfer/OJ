"""
試填法 + 組合數學

Similar:
- 3518. Smallest Palindromic Rearrangement II
- 3821. Find Nth Smallest Integer With K One Bits
"""

from math import comb


def solve():
    a, b, k = map(int, input().split())
    n = a + b

    # 試填法 + 組合數學
    ans = [""] * n
    for i in range(n):
        c = comb(a + b - 1, b)
        if k <= c:
            ans[i] = "a"
            a -= 1
        else:
            ans[i] = "b"
            b -= 1
            k -= c

    print("".join(ans))


if __name__ == "__main__":
    solve()
