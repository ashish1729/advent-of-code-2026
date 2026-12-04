import sys

def valid(s, n, k):
    seenChar = ['-'] * k
    for start in range(k):
        for i in range(start, n, k):
            if s[i] == '?' or seenChar[start] == s[i]: 
                continue
            if seenChar[start] != '-':
                return False
            seenChar[start] = s[i]
    return True

def minLength(s):
    n = len(s)
    for chunkSize in range(1,n):
        if valid(s,n,chunkSize):
            return chunkSize
    return n

inputLines = sys.stdin.read().splitlines()
print(sum([minLength(s) for s in inputLines]))

