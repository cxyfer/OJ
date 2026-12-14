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
    xyz = query(1, 3)
    y = xy + yz - xyz
    x = xy - y
    z = yz - y

    ans = [x, y, z] + [0] * (n - 3)
    s = x + y + z
    for i in range(4, n + 1):
        v = query(1, i) - s
        s += v
        ans[i - 1] = v
    answer(ans)


if __name__ == "__main__":
    solve()
