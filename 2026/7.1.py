froms = {}
locs = {}
betweens = {}

with open("7.txt") as f:
    for line in f:
        if " at " in line:
            a, b = [int(x) for x in line.split()[-1].split(",")]
            locs[line.split()[0]] = a, b
        elif " between " in line:
            a, *_, b = line.split()[-3:]
            betweens[line.split()[0]] = a, b
        elif " from " in line:
            source, _, coords, *_, dest = line.split()
            froms[source] = tuple(int(x) for x in coords.split(",")), dest

#print(froms)
#print(locs)
#print(betweens)

def get_coords(node):
    def process(node):
        if not dag[node]:
            return locs[node]
        elif node in betweens:
            a, b = betweens[node]
            a = process(a)
            b = process(b)
            return (a[0] + b[0]) // 2, (a[1] + b[1]) // 2
    
        offset, dest = froms[node]
        coords = process(dest)
        return offset[0] + coords[0], offset[1] + coords[1]

    stack = [node]
    dag = {}

    while stack:
        node = stack.pop()
        dag[node] = []

        if node in betweens:
            a, b = betweens[node]
            dag[node].append(a)
            dag[node].append(b)
            stack.append(a)
            stack.append(b)
        elif node in froms:
            _, dest = froms[node]
            dag[node].append(dest)
            stack.append(dest)

    return process(node)


print(",".join([str(x) for x in get_coords("SHOVEL")]))

# part 2

# no luck even after changing the stack to build the "X" dag.
# plainly visible in the input that X's deps are junk.

# my hunch is that if we plot coords we'll see an X?
# basically make a dag for every leaf node, normalize coords
# and render ascii, see what it looks like.
# tried the above quickly and didn't see anything, just two random clusters.

# next idea is seeing if there are just a few that create an "X",
# either immediately adjacent or with some space between them.
# tried that too quickly and nothing obvious.

#graph = []
#for x in [*froms, *locs, *betweens]:
#    try:
#        graph.append(get_coords(x))
#    except:
#        pass
#
#print([[x[0] - 10000, x[1] - 10000] for x in graph])
