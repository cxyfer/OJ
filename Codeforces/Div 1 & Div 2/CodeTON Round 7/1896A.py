"""
對於最大值，只要他不要位於第一個位置，就能用類似冒泡排序的方式把它移到最後面。
此時可以轉換成大小為 n - 1 的子問題，判斷方式同理。
因此只需要判斷 A[0] 是否為最小值即可。
"""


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
