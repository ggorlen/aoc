from collections import defaultdict

with open("8.txt") as f:
    grid = [list(x.strip()) for x in f.readlines()]

resonances = set()
locs = defaultdict(list)

for i, row in enumerate(grid):
    for j, cell in enumerate(row):
        if cell != ".":
            locs[cell].append((i, j))

# part 1
for k, v in locs.items():
    for i, a in enumerate(v):
        for b in v[i+1:]:
            x_dist = abs(a[1] - b[1])
            y_dist = abs(a[0] - b[0])

            # lower point
            if a[1] < b[1]:
                x1 = b[1] + x_dist
            else:
                x1 = b[1] - x_dist

            y1 = y_dist + b[0]

            if (
                y1 >= 0 and y1 < len(grid) and
                x1 >= 0 and x1 < len(grid[0])
            ):
                grid[y1][x1] = '^'
                resonances.add((y1, x1))

            # upper point
            if a[1] < b[1]:
                x2 = a[1] - x_dist
            else:
                x2 = a[1] + x_dist

            y2 = a[0] - y_dist

            if (
                y2 >= 0 and y2 < len(grid) and
                x2 >= 0 and x2 < len(grid[0])
            ):
                grid[y2][x2] = '&'
                resonances.add((y2, x2))

print(len(resonances))

# part 2
for k, v in locs.items():
    for i, a in enumerate(v):
        resonances.add(a)

        for b in v[i+1:]:
            resonances.add(b)
            x_dist = abs(a[1] - b[1])
            y_dist = abs(a[0] - b[0])

            # lower point
            if a[1] < b[1]:
                x1 = b[1] + x_dist
                x_step = x_dist
            else:
                x1 = b[1] - x_dist
                x_step = -x_dist

            y1 = y_dist + b[0]
            y_step = y_dist

            while (
                y1 >= 0 and y1 < len(grid) and
                x1 >= 0 and x1 < len(grid[0])
            ):
                grid[y1][x1] = '#'
                resonances.add((y1, x1))
                x1 += x_step
                y1 += y_step

            # upper point
            if a[1] < b[1]:
                x2 = a[1] - x_dist
                x_step = -x_dist
            else:
                x2 = a[1] + x_dist
                x_step = x_dist

            y2 = a[0] - y_dist
            y_step = -y_dist

            while (
                y2 >= 0 and y2 < len(grid) and
                x2 >= 0 and x2 < len(grid[0])
            ):
                grid[y2][x2] = '#'
                resonances.add((y2, x2))
                x2 += x_step
                y2 += y_step

print(len(resonances))
