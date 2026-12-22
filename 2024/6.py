with open("6.txt") as f:
    grid = [[y for y in x.strip()] for x in f.readlines()]

def run():
    for y, x in enumerate(grid):
        for x, c in enumerate(x):
            if c == "^":
                guard_x = x
                guard_y = y
                guard_dx = 0
                guard_dy = -1

    visited = set([(guard_x, guard_y)])
    visited_with_dirs = set([(guard_x, guard_y, guard_dx, guard_dy)])

    while True:
        guard_x += guard_dx
        guard_y += guard_dy

        if (guard_x, guard_y, guard_dx, guard_dy) in visited_with_dirs:
            return False

        if (
            guard_x < 0 or guard_x >= len(grid[0]) or
            guard_y < 0 or guard_y >= len(grid)
        ):
            return visited

        if grid[guard_y][guard_x] == "#":
            # go back to prev square
            guard_x -= guard_dx
            guard_y -= guard_dy

            if guard_dx == 1:
                # we were heading right; now head down
                guard_dy = 1
                guard_dx = 0
            elif guard_dx == -1:
                # we were heading left; now head up
                guard_dy = -1
                guard_dx = 0
            elif guard_dy == 1:
                # we were heading down; now head left
                guard_dy = 0
                guard_dx = -1
            elif guard_dy == -1:
                # we were heading up; now head right
                guard_dy = 0
                guard_dx = 1
        #else:
        #    grid[guard_y][guard_x] = "X"

        visited.add((guard_x, guard_y))
        visited_with_dirs.add((guard_x, guard_y, guard_dx, guard_dy))

print(len(run()))
total = 0

# part 2, this is slow and could be optimized
for y in range(len(grid)):
    for x in range(len(grid[y])):
        if grid[y][x] == ".":
            # try putting an obstacle here, see if a loop occurs
            grid[y][x] = "#"

            if run() is False:
                total += 1

            # ... then remove the obstacle
            grid[y][x] = "."

print(total)
