dirs = {
    "R": (1, 0),
    "L": (-1, 0),
    "U": (0, -1),
    "D": (0, 1),
}
tail = [(0, 0) for _ in range(2)]
last_tail = [(0, 0) for _ in range(2)]
tail_locs = set([(0, 0)])

'''
incomplete part 2

algo for each step:
move the first tail seg
for each tail after the first:
    tail[i].last_pos = tail[i].current_pos
    if the tail in front of it's new pos is too far ahead:
        move the current tail pos to the tail in front of it's last pos

welp it turns out from the ascii they give you that the logic isn't this
at all; unclear what's supposed to happen tbh. entire tail "bumps" up
on diagonals in an unclear manner and stops following the next seg.
'''

with open("9.txt") as f:
    for line in f:
        direction, steps = line.split()
        steps = int(steps)
        x, y = dirs[direction]

        for _ in range(steps):
            last_tail[0] = tail[0]
            tail[0] = tail[0][0] + x, tail[0][1] + y

            for i, seg in enumerate(tail):
                 if i == 0:
                    continue

                 last_tail[i] = seg
                 is_tail_close = False

                 for xx in range(-1, 2):
                     for yy in range(-1, 2):
                         if (
                             seg[0] == tail[i-1][0] + xx and
                             seg[1] == tail[i-1][1] + yy
                         ):
                             is_tail_close = True

                 if not is_tail_close:
                     tail[i] = last_tail[i-1]

                     if i == len(tail) - 1:
                         tail_locs.add(tail[i])

            #for j in range(-8, 1):
            #    for i in range(-0, 10):
            #        if (i, j) in tail:
            #            idx = tail.index((i, j))
            #            if idx == 0:
            #                print("H", end="")
            #            else:
            #                print(idx,end="")
            #        else:
            #            print(".", end="")
            #    print()
            #print()
            #input()
print(len(tail_locs))
#print((tail_locs))
#for j in range(-8, 1):
#    for i in range(-0, 10):
#        if (i, j) in tail_locs:
#            print("x", end="")
#        else:
#            print(".", end="")
#    print()
#print()
#input()
