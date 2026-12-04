from itertools import permutations

with open("2.txt") as f:
    orig_program = f.readline().strip()

best = 0
steps = "roygbv"

for order in permutations(steps):
    idx = 0
    total = 0
    program = sorted(orig_program, key=order.index)

    for op in program:
        op_idx = steps.index(op)

        if op_idx < idx:
            total += op_idx - idx + len(steps)
        elif op_idx == idx:
            total += len(steps)
        else:
            total += op_idx - idx

        idx = op_idx

    best = max(total, best)
    # likely there is some best order we can hardcode
    # print("".join(order), total)

print(best)
