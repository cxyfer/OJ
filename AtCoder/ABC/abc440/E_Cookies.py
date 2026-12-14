from heapq import heappush, heappop


def solve():
    n, k, x = map(int, input().split())
    A = list(map(int, input().split()))

    if n == 1:
        print(A[0] * k)
        return

    A.sort(reverse=True)
    ans = [A[0] * k]
    hp = [(-(A[0] * k - A[0] + A[1]), 1, 1)]
    while len(ans) < x:
        d, i, cnt = heappop(hp)
        d = -d
        ans.append(d)
        if cnt < k:
            heappush(hp, (-(d - A[0] + A[i]), i, cnt + 1))
        if i + 1 < len(A):
            heappush(hp, (-(d - A[i] + A[i + 1]), i + 1, cnt))
    print(*ans, sep="\n")


if __name__ == "__main__":
    solve()
