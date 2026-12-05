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

ans = {0}
layer = {0}

for _ in range(3):
    nextLayer = set()
    for x in layer:
        nextLayer.update(processMain(x))

    ans.update(nextLayer)
    layer = nextLayer

print(sum(ans))