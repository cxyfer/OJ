from collections import Counter


def solve():
    n = int(input())
    A = list(map(int, input().split()))
    cnt = Counter(A)

    if len(cnt) == 1:
        print("Yes")
    elif len(cnt) >= 3:
        print("No")
    else:
        v1, v2 = cnt.values()
        print("Yes" if abs(v1 - v2) == (n & 1) else "No")


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
