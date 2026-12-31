import re
from collections import deque


def solve(a, b, prize):
    # x, y, a presses, b presses
    a_cost = 3
    b_cost = 1
    q = deque([(0, 0, 0, 0)])
    seen = {} # map coords to cost

    while q:
        x, y, a_presses, b_presses = q.popleft()
        cost = a_presses * a_cost + b_presses * b_cost

        if (x, y) in seen: # and seen[(x, y)] <= cost: # this part isn't necessary
            continue

        seen[(x,y)] = cost

        if (x, y) == prize:
            return cost
        elif a_presses > 100 and b_presses > 100:
            return None

        q.append([x + b[0], y + b[1], a_presses, b_presses + 1])
        q.append([x + a[0], y + a[1], a_presses + 1, b_presses])


with open("13.txt") as f:
    total_tokens = 0

    for line in f:
        if not line.strip():
            continue

        x, y = [int(x) for x in re.findall(r"\d+", line)]

        if line.startswith("Button A"):
            a = x, y
        elif line.startswith("Button B"):
            b = x, y
        else:
            prize = x, y
            min_tokens = solve(a, b, prize)

            if min_tokens:
                total_tokens += min_tokens

print(total_tokens)

