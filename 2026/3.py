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
# part 2: iterate 0-square_size - 1
# this offset is:
# - added to X axis of NE
# - added to Y axis of NW
# - subbed from X axis of SE
# - subbed from Y axis of SW
