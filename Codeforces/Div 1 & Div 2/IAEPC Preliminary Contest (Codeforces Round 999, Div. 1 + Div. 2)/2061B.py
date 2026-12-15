import sys

input = sys.stdin.readline


def solve():
    n = int(input())
    A = list(map(int, input().split()))
    A.sort()

    idx = -1
    for i in range(n - 1):
        if A[i] == A[i + 1]:
            idx = i

    if idx == -1:
        print(-1)
        return

    x = A[idx]
    B = A[:idx] + A[idx + 2 :]
    for i in range(n - 3):
        if B[i + 1] - B[i] < 2 * x:
            print(x, x, B[i], B[i + 1])
            return

    print(-1)


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
