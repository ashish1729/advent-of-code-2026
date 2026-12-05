import sys
sys.setrecursionlimit(10001)

def change(val, a, b):
    return int(str(val).replace(a,b))

def octal(val):
    return int(oct(val)[2:])

def processSample(val): # [9] [*9] [/2] [1->9] [oct] [bksp]
    return [ val * 10 + 9, val * 9, val // 2, 
            change(val, '1', '9'), octal(val), val // 10 ]

def processMain(val): # [oct] [1->9] [9] [/3] [0->5] [*9] [bksp] [*7] [4]
    return [ octal(val), change(val, '1', '9'), 10 * val + 9, val // 3,
            change(val, '0', '5'), val * 9, val // 10, val * 7, val * 10 + 4 ]

n = 10 ** 4
adj = []
seen = [False] * n

for i in range(n):
    adj.append(list(set(processMain(i))))

def dfs(node):
    if node >= n or seen[node]:
        return

    seen[node] = True
    for ngbr in adj[node]:
        dfs(ngbr)

dfs(0)
print(sum([i for i in range(n) if seen[i]]))
