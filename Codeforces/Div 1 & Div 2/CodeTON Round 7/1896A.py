def solve():
    n = int(input())
    A = list(map(int, input().split()))
    assert len(A) == n

    if A[0] != min(A):
        print("NO")
    else:
        print("YES")


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
