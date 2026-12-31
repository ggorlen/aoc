tail = 0, 0
head = 0, 0
last_head = 0, 0
dirs = {
    "R": (1, 0),
    "L": (-1, 0),
    "U": (0, -1),
    "D": (0, 1),
}
tail_locs = set((0, 0),)

with open("9.txt") as f:
    for line in f:
        direction, steps = line.split()
        steps = int(steps)
        x, y = dirs[direction]

        for _ in range(steps):
            last_head = head
            head = head[0] + x, head[1] + y
            is_tail_close = False

            for xx in range(-1, 2):
                for yy in range(-1, 2):
                    if tail[0] == head[0] + xx and tail[1] == head[1] + yy:
                        is_tail_close = True

            if not is_tail_close:
                tail = last_head
                tail_locs.add(tail)

print(len(tail_locs))
