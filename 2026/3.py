with open("3.txt") as f:
    grid = [x.strip() for x in f.readlines()]

squares = 0
tree_locs = set()
trees_by_row = []

for i, row in enumerate(grid):
    trees_by_row.append([])

    for j, cell in enumerate(row):
        if cell == "#":
            tree_locs.add((i, j))
            trees_by_row[-1].append((i, j))

for row in trees_by_row:
    for i, nw_cell in enumerate(row):
        for j in range(i + 1, len(row)):
            ne_cell = row[j]
            square_size = ne_cell[1] - nw_cell[1]
            sw_corner = (nw_cell[0] + square_size, nw_cell[1])
            se_corner = (ne_cell[0] + square_size, ne_cell[1])

            if sw_corner in tree_locs and se_corner in tree_locs:
                squares += 1

print(squares)

# part 2, slow but works
squares = 0
tree_locs = list(tree_locs)
used = set()

for i, a in enumerate(tree_locs):
    for j in range(i + 1, len(tree_locs)):
        b = tree_locs[j]
        dy = b[0] - a[0]
        dx = b[1] - a[1]
        c = (a[0] + dx, a[1] - dy)
        d = (b[0] + dx, b[1] - dy)
        k = tuple(sorted((a, b, c, d)))

        if c in tree_locs and d in tree_locs and k not in used:
            used.add(k)
            squares += 1

print(squares)
