MAX_X = int(1e6) + 5


def solve():
    n = int(input())

    divcnt = [0] * MAX_X
    for i in range(1, MAX_X):
        for j in range(i, MAX_X, i):
            divcnt[j] += 1

    for _ in range(n):
        x = int(input())
        print(divcnt[x])


if __name__ == "__main__":
    solve()
