with open("12.txt") as f:
    grid = [x.strip() for x in f.readlines()]

def find_perim_value(y, x, seen):
    dirs = (0, 1), (1, 0), (-1, 0), (0, -1)
    plot = []
    stack = [(y, x)]

    while stack:
        curr = stack.pop()

        if curr in seen:
            continue

        plot.append(curr)
        seen.add(curr)

        for yy, xx in dirs:
            yy += curr[0]
            xx += curr[1]

            if (
                yy >= 0 and xx >= 0 and
                yy < len(grid) and xx < len(grid[0]) and
                grid[yy][xx] == grid[curr[0]][curr[1]]
            ):
                stack.append((yy, xx))
    
    perimeter = 0

    for y, x in plot:
        for yy, xx in dirs:
            yy += y
            xx += x

            if (
                yy < 0 or xx < 0 or
                yy >= len(grid) or xx >= len(grid[0]) or
                grid[yy][xx] != grid[y][x]
            ):
                perimeter += 1

    return len(plot) * perimeter


pt1_seen = set()
pt1_total = 0
for y, row in enumerate(grid):
    for x in range(len(row)):
        pt1_total += find_perim_value(y, x, pt1_seen)

print(pt1_total)
# plan for part 2: run along the edge, counting every turn
# it's going to have to be from the inside though, first doing the outer
# edge then doing the inner edge
# idea: for the outer edge, we can do a flood fill to fill in any interior
# spaces like the A B example, then we can easily detect the outer edge
# for the inner edge, 

# can also dfs in from the exterior to find the outer edge, then traverse along it and count turns
# could also rep sides with nodes like 'nesw' links

