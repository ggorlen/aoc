def score_trailhead(y, x, visited=None):
    if visited and (y, x) in visited:
        return 0
    elif visited is not None:
        visited.add((y, x))

    if grid[y][x] == 9:
        return 1

    score = 0
    dirs = (0, 1), (0, -1), (1, 0), (-1, 0)

    for (yy, xx) in dirs:
        yy += y
        xx += x

        if (
            yy >= 0 and xx >= 0 and
            yy < len(grid) and xx < len(grid[0]) and
            grid[yy][xx] - 1 == grid[y][x]
        ):
            score += score_trailhead(yy, xx, visited)

    return score

with open("10.txt") as f:
    grid = [[int(y if y.isdigit() else -1) for y in x.strip()] for x in f.readlines()]

pt1_total = 0
pt2_total = 0
for y, row in enumerate(grid):
    for x, cell in enumerate(row):
        if cell == 0:
            pt1_total += score_trailhead(y, x, visited=set())
            pt2_total += score_trailhead(y, x)

print(pt1_total)
print(pt2_total)
