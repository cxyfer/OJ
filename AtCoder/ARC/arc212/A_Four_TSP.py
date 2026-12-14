MOD = 998244353


def solve():
    k = int(input())

    ans = 0
    U = k - 3
    for a in range(1, U - 1):
        for b in range(1, U - a):
            c = U - a - b
            ans = (ans + a * b * c * (k - 1 - max(a, b, c))) % MOD
    print(ans)


if __name__ == "__main__":
    solve()
