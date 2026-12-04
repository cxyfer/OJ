def solve():
    n = int(input())
    A = list(map(int, input().split()))
    assert len(A) == n

    if n == 1:
        ans = 1
    else:
        ans = sum(1 / max(A[i], A[(i + 1) % n]) for i in range(n))
    print(f"{ans:.14f}")


if __name__ == "__main__":
    solve()
