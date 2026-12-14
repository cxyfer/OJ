"""
P13457 [GCJ 2008 #1A] Minimum Scalar Product
https://www.luogu.com.cn/problem/P13457
"""


def solve(kase):
    n = int(input())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    assert len(A) == n and len(B) == n

    A.sort()
    B.sort(reverse=True)

    ans = sum(a * b for a, b in zip(A, B))
    print(f"Case #{kase}: {ans}")


if __name__ == "__main__":
    t = int(input())
    for kase in range(1, t + 1):
        solve(kase)
