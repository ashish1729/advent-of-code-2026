import sys

inputText = sys.stdin.readlines()
ar = [line.rstrip() for line in inputText]

TREE = '#'
N = len(ar)
M = len(ar[0])
# print(N,M)

ans = 0

for x in range(N):
    for y in range(M):
        if ar[x][y] == TREE:
            for side in range(1,N):
                a = x + side
                b = y + side
                if a < N and b < M and ar[a][b] == TREE and ar[x][b] == TREE and ar[a][y] == TREE:
                    ans += 1


print(ans)





