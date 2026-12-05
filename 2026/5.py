def press(op, val=0):
    if op == "oct":
        return int(str(oct(val))[2:])
    elif op == "bksp":
        return 0 if len(str(val)) == 1 else int(str(val)[:-1])
    elif op[0] == "/":
        return val // int(op[1:])
    elif op[0] == "*":
        return val * int(op[1:])
    elif "->" in op:
        a, b = op.split("->")
        return int(str(val).translate(str.maketrans({a: b})))

    return int(op) if val == 0 else int(str(val) + op)


def p1(buttons, depth=3, num=0, result=None, seen=None):
    if result == None:
        result = set()

    if depth <= 0:
        return

    for button in buttons:
        n = press(button, num)
        result.add(n)
        p1(buttons, depth - 1, n, result, seen)

    return result


def p2(buttons, num=0, result=None, seen=None):
    if result == None:
        result = set()

    if seen == None:
        seen = set()

    if num in seen:
        return

    seen.add(num)

    for button in buttons:
        n = press(button, num)
    
        if len(str(n)) > 4:
            continue

        result.add(n)
        p2(buttons, n, result, seen)

    return result


with open("5.txt") as f:
    buttons = [x.strip("[]") for x in f.readline().strip().split(" ")]

print(sum(p1(buttons)))

import sys
sys.setrecursionlimit(5000)

print(sum(p2(buttons)))
