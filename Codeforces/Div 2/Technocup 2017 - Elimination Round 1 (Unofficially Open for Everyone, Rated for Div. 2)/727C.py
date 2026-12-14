def query(i: int, j: int) -> int:
    print(f"? {i} {j}", flush=True)
    return int(input())


def answer(ans: list[int]) -> None:
    print("!", *ans, sep=" ", flush=True)


def solve():
    n = int(input())

    # 解方程
    xy = query(1, 2)
    yz = query(2, 3)
    xz = query(1, 3)
    x = (xy + xz - yz) // 2
    y = xy - x
    z = xz - x

    ans = [x, y, z] + [0] * (n - 3)
    for i in range(4, n + 1):
        ans[i - 1] = query(1, i) - x
    answer(ans)


if __name__ == "__main__":
    solve()
