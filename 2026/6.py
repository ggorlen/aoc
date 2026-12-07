from collections import defaultdict, deque

graph = defaultdict(list)
corners = []

with open("6.txt") as f:
    for line in f.readlines():
        src, dests = line.strip().split("-")
        dests = dests.split(",")
        graph[src].extend(dests)

        for dest in dests:
            graph[dest].extend([src])

for k, v in graph.items():
    if len(v) == 2:
        corners.append(k)

dists = defaultdict(list)
for corner in corners:
    q = deque([(corner, 0)])
    seen = set()

    while q:
        curr, dist = q.popleft()

        if curr in seen:
            continue

        seen.add(curr)
        dists[curr].extend([dist,])

        for neighbor in graph[curr]:
            q.append((neighbor, dist + 1))

for k, v in dists.items():
    if all([x == v[0] for x in v]):
        #min_dist = sum(v)
        min_id = k
        #print(v) # [40, 40, 40, 40] for full input

# Part 1
print(min_id)

# Part 2 -- this is a complete mess, need to properly code it up although I did get the right

'''
final explanation for how i figured out part 2:
- running a BFS from each of the given ids finds the nearest wall (node with 3 neighbors)
- from that, you can scan along the walls and find the corners
- from the distances to walls you can figure out the top-left corner offsets
   - TODO clarify exact algorithm, just looking at the chart and analyzing made it obvious,
          but ideally it'd be coded.

cheapo insight after the fact (untested): could just brute force it: try every offset 0-100 for the top-left corner x and y and see if all 3 coords match. I guess you still need to use some BFSes to find the top-left corner, but you can find the corners and try all 4. more precise algo:
find the corners by filtering to any nodes with 2 neighbors.
for 0..100 y:
  for 0..100 x:
    for corner of corners:
      set corner cord as [x,y]
      for direction in horiz, vertical:
        iterate along wall to next corner, filling in assuming that direction x+1 or y+1 if horiz/ver
      then run the '# assuming entire top row is filled in coords' algorithm to fill in the rest of the grid
      check if all 3 provided reference points match; if so, lookup the missing 4th point and end
'''


# part 2:
coords = {
    "1": [47, 30],
    "2": [29, 59],
    "3": [56, 35],
}
print(len(graph), 'x')
print('corners', corners)
for corner in ['1','2','3']:
    q = deque([(corner, 0)])
    seen = set()

    while q:
        curr, dist = q.popleft()

        if curr in seen:
            continue

        #print(graph[curr])
        if curr == "2026":
            print('>', dist, curr, corner)
        # dist to side
        #if len(graph[curr]) == 3:
        #    print('>', dist, curr, corner)
        #    break
        seen.add(curr)
        dists[curr].extend([dist,])

        for neighbor in graph[curr]:
            q.append((neighbor, dist + 1))
# given these coords, we can then set coords for every other ID with the following algo:
# - run bfs from "1" to "2" tracking the steps horiz/vertically to discover their relative orientation
# - once we know the relative positions of "1" and "2", we can then retrace the path, filling in each step with its known coordinate. for example, first step in the BFS
# then run a bfs to the target id from each of the above, should then be able to
# figure out the direction and fill in 

# PROBLEM how do we know whether a step goes vertical or horizontal? in the example, there's
# a purely vertical movement so a BFS between those two coords can definitively allow us to label all coords between them.

# maybe we can run a bfs from the target id, and then see when it reaches each known coord.

# another idea: run bfs from each of the known coords to CORNERS and see how many steps there are to each corner? this would prove which quadrant each one is in, although not sure how that helps

# another idea: run bfs from each of the known coords to the CENTER and see how many steps there are to that. bfs from corners to center should be able to give us coords of center perhaps, since we know there's an even number of steps in each dir?

# so putting the above together: run BFS from each ID to the corner to figure nearest corner, then
# from corner to center

# another idea: use sides and corners. 

# center is 40 steps away from each corner
# total number of ids is 1681, so the grid must be 41x41. but how is 59 possible? there's an OFFSET

# computing from each corner to its nearest id:
# dist corner    known_id
# 13   999    -> 3
# 35   400    -> 3
# 31   1502   -> 1
# 16   1321   -> 2
# The light with ID 1 goes at coordinates 47,30. top right quad?
# The light with ID 2 goes at coordinates 29,59. bottom left quad?
# The light with ID 3 goes at coordinates 56,35. top right quad?
# 999 is top right?
# 1321 is bottom left corner?
# 400 is ???
# 1502 is top left corner?

# dists from known ids to center (1298):
# dist center_id known_id
# 23   1298      1
# 24   1298      2
# 27   1298      3

# could try computing known ids to the center with up/down distance breakdown so we can see if anything is orthogonal to the center

# could also try computing a ring of possible candidate distances from the center for a particular id, then also compute the same ring of distances from each corner. for a given id, it's likely there's only one candidate id where both rings overlap. from that, we know the coords of the center and the cords of the id, so we can then compute the coords of the corner? repeat for all 4 corners.

# how about this: bfs from a known coord id--when you hit a 3-linked element, then you're at the edge, which means you know the edge is either a vertical or horizontal direct line from the known id, and so we should be able to determine its x or y coordinate perfectly, then go from there, skirting along the edges to find the nearest corner
# dist side_id known_id
# 4    849     1
# 7    1106    2
# 4    1211    3

# ok so both 1106 and 1211 go to corner 400 via bfs to the nearest side, and do so in different sides! can we determine which is horiz and which is vertical?
#side to corners:
# 1 [47,30] -> 849 nearest side  -> [999 (close, 13), 1502 (far, 27)] corners -> prob top right?
# 2 [29,59] -> 1106 nearest side -> [1321 (close, 9), 400 (far, 31)] corners -> prob bottom left?
# 3 [56,35] -> 1211 nearest side -> [999 (close, 9),  400 (far)] corners -> prob top right?
# when going along sides in the other direction, 849 and 1211 go to corner 999 and

print(graph['2026'],'2026')

# we can get 2 corners per id tho, if we dont stop at the first side, we still guarantee the second side we hit is a straight line, then we have definitive quadrants and nearest corner coords. or wait maybe we don't know which is horiz or vertical yet? also, this won't actually work because we can't guarantee second side is orthogonal

print('....', graph['849'])
xx = '1106'
seen = set()
i = 0
while len(graph[xx]) == 3 and  i < 50:
    i += 1
    print(xx, len(graph[xx]), graph[xx])
    seen.add(xx)
    if len(graph[xx]) == 2:break
    for yy in (graph[xx]):
        if len(graph[yy]) <= 3 and yy not in seen:
            xx = yy

print(xx, len(graph[xx]), graph[xx], i)
# another vague idea: pick one corner to be 0,0 and try stuff...?

# what if we just do a BFS from every known id to the target id, this gives me 3 dists but unknown
# how many vertical/horiz moves. basically we have 3 circles drawn from each known id.
# but is this enough to determine a single point? it may be so, since if the overlap of the 3
# circles all happens at one point, then we can determine the # of horiz/vertical moves? dunno, apparently this doesn't work

# dists from known ids to center (2026):
# dist dest_id start_id
# 30   2026    1 47,30
# 17   2026    2 29,59
# 34   2026    3 56,35


# WAIT A SEC--we maybe can find the second point of a BFS hitting a second wall like this:
# 1. run the normal BFS from a known id and find the first wall point.
# 2. iterate the wall and keep track of all wall ids as visited
# 3. run the BFS again and this time skip anything on that first wall
# 4. repeat and you can find distances to all 4 walls from all known ids!
# 5. from here should be able to get corners going and fill in the rest of the grid


coords['1502'] = [19,26] # these are the offsets
print(coords)
seen = set()
x = '1502'
while True:
    if seen and len(graph[x]) == 2:
        # at corner
        print(x)
        break
    
    seen.add(x)

    for xx in graph[x]:
        if xx not in seen and len(graph[xx]) <= 3:
            last_coords = coords[x]
            #print(last_coords)
            coords[xx] = [last_coords[0] + 1, last_coords[1]]
            x = xx

#for i, (k,v) in enumerate( list(coords.items())[3:]):
#    print(i, "\t", k,"\t",v)


del coords['1']
del coords['2']
del coords['3']
q = list(coords)
seen = set()
while q:
    # assuming entire top row is filled in coords
    # drain the entire queue and mark all nodes in the next row down with their coords
    # y + 1 for each one. then re-enqueue the entire row that was just marked with coords and repeat.
    next_row = []
    while q:
        x = q.pop()

        for xx in graph[x]:
            if xx not in coords:
                next_row.append(xx)
                x_coord = coords[x]
                coords[xx] = [x_coord[0], x_coord[1] + 1]

    q = next_row

print(coords['2026'])
