import sys

inputText = sys.stdin.readlines()
ar = [line.rstrip() for line in inputText]

TREE = '#'
N = len(ar)
M = len(ar[0])
# print(N,M)

trees = []
for i in range(N):
    for j in range(M):
        if ar[i][j] == TREE:
            trees.append((i,j))

tn = len(trees)
# print(tn)

midPointMap = {}

for i in range(tn):
    for j in range(i):
        mx = trees[i][0] + trees[j][0]
        my = trees[i][1] + trees[j][1]
        key = (mx,my)

        midPointMap.setdefault(key, [])
        midPointMap[key].append((i,j))


def distSquared(a,b, x,y):
    return (x-a)**2 + (y-b)**2

preComputedDistSquared = [[0 for _ in range(tn)] for _ in range(tn)]
for i in range(tn):
    for j in range(tn):
        preComputedDistSquared[i][j] = distSquared(trees[i][0], trees[i][1], trees[j][0], trees[j][1])


# we check if points formed by these four trees make a square
def check(ai, bi, ci, di): 

    # because map is based on midpoint
    # we have points in criss cross fashion ie
    # ai bi makes one diagonal
    # ci di makes other diagonal
    # so both diagonals have same midpoint

    diag = preComputedDistSquared[ai][bi]
    side = preComputedDistSquared[ai][ci]

    return (diag == preComputedDistSquared[di][ci] 
            and diag == 2*side
            and side == preComputedDistSquared[bi][ci]
            and side == preComputedDistSquared[bi][di]
            and side == preComputedDistSquared[ai][di])


ans = 0
for points in midPointMap.values():
    pn = len(points)
    for i in range(pn):
        for j in range(i):
            if (check(points[i][0], points[i][1], points[j][0], points[j][1])):
                ans += 1

print(ans)
