import sys
from collections import Counter
from functools import reduce

items = Counter(map(int,sys.stdin.read().splitlines())).most_common()[-3:]
print(reduce(lambda a,b: a*b[0], items, 1))