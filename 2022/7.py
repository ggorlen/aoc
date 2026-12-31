class Node:
    def __init__(self, name=None, parent=None):
        self.name = name
        self.parent = parent
        self.dirs = []
        self.files = []

    def p(self):
        stack = [[self, 0]]

        while stack:
            curr, level = stack.pop()
            print("  " * level + curr.name + "/")

            for d in curr.dirs:
                stack.append([d, level + 1])
            for f in curr.files:
                print("  " + "  " * level + f[1], f[0])

    def __repr__(self):
        return self.name


def find_large_dirs(node, result):
    size = 0

    for f in node.files:
        size += f[0]

    for d in node.dirs:
        size += find_large_dirs(d, result)

    result.append([node, size])
    return size


tree = Node("/")
current = tree

with open("7.txt") as f:
    for line in f:
        if line.startswith("$ cd"):
            op = line.split().pop()

            if op == "/":
                current = tree
            elif op == "..":
                current = current.parent
            else:
                current = next(x for x in current.dirs if x.name == op)
        elif line.startswith("dir"):
            name = line.split().pop()
            current.dirs.append(Node(name, parent=current))
        elif not line.startswith("$"):
            size, name = line.split()
            current.files.append((int(size), name))

#tree.p()
result = []

# part 1
max_size = 100_000
used_space = find_large_dirs(tree, result)
print(sum([x[1] for x in result if x[1] <= max_size]))

# part 2
fs_space = 70_000_000
target_free_space = 30_000_000
best_size = best_space = float("inf")

for node, space in result:
    space_after_deletion = fs_space - used_space + space
    if space_after_deletion >= target_free_space:
        if space_after_deletion < best_space:
            best_space = space_after_deletion
            best_size = space

print(best_size)

