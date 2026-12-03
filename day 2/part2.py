instruction = input()
n = len(instruction)

base = "roygbv"
bn = len(base)

ans = 0
visitedInstruction = [False] * n
currChar = 'r'

def distance(c1, c2):
    id1 = base.index(c1)
    id2 = base.index(c2)

    diff = id2-id1
    return diff if diff > 0 else bn+diff

for _ in range(n):
    maxDistance = -1
    idForMaxDist = -1

    for i in range(n):
        if not visitedInstruction[i]:
            dist = distance(currChar, instruction[i])

            if dist > maxDistance:
                maxDistance = dist
                idForMaxDist = i

    ans += maxDistance
    currChar = instruction[idForMaxDist]
    visitedInstruction[idForMaxDist] = True

print(ans)
