from heapq import nsmallest


def solve():
    n = int(input())
    A = list(map(int, input().split()))
    assert len(A) == n

    # print(*sorted(range(1, n + 1), key=lambda x: A[x - 1])[:3])
    print(*nsmallest(3, range(1, n + 1), key=lambda x: A[x - 1]))


if __name__ == "__main__":
    solve()
