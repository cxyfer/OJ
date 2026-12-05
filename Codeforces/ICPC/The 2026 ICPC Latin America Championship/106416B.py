from heapq import heappop, heappush, heapify


def solve():
    n = int(input())
    A = list(map(int, input().split()))

    hp = [(v, i) for i, v in enumerate(A)]
    heapify(hp)

    ans = []
    for i in range(n - 1):
        while True:
            # 懶刪除堆，維護 A[i] 右邊最小的元素
            while hp and (hp[0][1] <= i or A[hp[0][1]] != hp[0][0]):
                heappop(hp)
            if not hp or hp[0][0] >= A[i]:
                break

            _, j = heappop(hp)
            ans.append(f"{i + 1} {j + 1}")
            s = A[i] + A[j]
            A[i] = s >> 1
            A[j] = (s + 1) >> 1
            heappush(hp, (A[j], j))

    print(len(ans))
    print(*ans, sep="\n")


if __name__ == "__main__":
    solve()
