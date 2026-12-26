# idea: instead of following the instructions for iterating repeatedly,
# better to expand each stone individually to see how many it ultimately makes,
# since each expansion subtree doesn't interact with any other subtree.
# then memoize overlapping subproblems.

def expand(val, steps=75):
    k = val, steps

    if k in memo:
        return memo[k]

    if steps == 0:
        return 1

    if val == "0":
        memo[k] = expand("1", steps - 1)
        return memo[k]

    length = len(val)
    if length % 2 == 0:
        a = expand(val[:length//2], steps - 1)
        b = expand(str(int(val[length//2:])), steps - 1)
        memo[k] = a + b
        return memo[k]

    memo[k] = expand(str(int(val) * 2024), steps - 1)
    return memo[k]


with open("11.txt") as f:
    stones = f.readline().strip().split()

pt1_total = 0
pt2_total = 0
memo = {}

for i, x in enumerate(stones):
    pt1_total += expand(x, steps=25)
    pt2_total += expand(x, steps=75)

print(pt1_total)
print(pt2_total)
