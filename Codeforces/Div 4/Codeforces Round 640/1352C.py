def solve1():
    n, k = map(int, input().split())

    def check(x: int) -> bool:
        return x - x // n >= k

    left, right = 1, 2 * k
    while left <= right:
        mid = (left + right) // 2
        if check(mid):
            right = mid - 1
        else:
            left = mid + 1

    print(left)


def solve2():
    n, k = map(int, input().split())

    ans = k + (k - 1) // (n - 1)
    print(ans)


# solve = solve1
solve = solve2

if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
