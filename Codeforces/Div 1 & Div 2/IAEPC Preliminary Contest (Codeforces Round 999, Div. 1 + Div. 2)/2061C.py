from collections import defaultdict

MOD = 998244353


def solve1():
    n = int(input())
    A = [0] + list(map(int, input().split()))

    f0, f1 = defaultdict(int), defaultdict(int)
    f0[0] = 1
    for i in range(1, n + 1):
        nf0, nf1 = defaultdict(int), defaultdict(int)
        nf0[A[i]] = (f0[A[i]] + f1[A[i]]) % MOD
        nf1[A[i - 1] + 1] = f0[A[i - 1]]
        f0, f1 = nf0, nf1

    assert len(f0) == 1 and len(f1) == 1

    ans = (sum(f0.values()) + sum(f1.values())) % MOD
    print(ans)


def solve2():
    n = int(input())
    A = [0] + list(map(int, input().split()))

    f0, f1 = 1, 0
    for i in range(1, n + 1):
        nf0 = 0
        if A[i] == A[i - 1]:
            nf0 += f0
        if i >= 2 and A[i] == A[i - 2] + 1:
            nf0 += f1
        nf1 = f0
        
        f0, f1 = nf0 % MOD, nf1

    print((f0 + f1) % MOD)


# solve = solve1
solve = solve2

if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
