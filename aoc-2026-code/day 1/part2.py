import sys
from collections import Counter
from functools import reduce

nums = map(int,sys.stdin.read().splitlines())
items = Counter(nums).most_common()
leastFrequent3 = items[-3:]

print(reduce(lambda a,b: a*b[0], leastFrequent3, 1))