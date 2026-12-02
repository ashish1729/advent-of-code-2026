instruction = input()
base = "roygbv"
bn = len(base)
ans = 0

for c in instruction:
    while base[(ans + 1) % bn] != c:
        ans += 1
    ans += 1

print(ans)