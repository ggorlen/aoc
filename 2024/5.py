from collections import defaultdict

comes_before = defaultdict(list)
pt1_total = 0
pt2_total = 0

with open("5.txt") as f:
    for line in f:
        if "|" in line:
            a, b = line.strip().split("|")
            comes_before[a].append(b)
            continue
        elif line == "\n":
            continue

        line = line.strip().split(",")
        valid = True

        for i, x in enumerate(line):
            for j in range(0, i):
                if x in comes_before and line[j] in comes_before[x]:
                    valid = False
                    break

        if valid:
            pt1_total += int(line[len(line)//2])
            continue

        ordered = []
        while True:
            did_reorder = False

            for i, x in enumerate(line):
                is_ok = True

                for j in range(i + 1, len(line)):
                    if line[j] in comes_before and x in comes_before[line[j]]:
                        is_ok = False
                        break

                if is_ok:
                    ordered.append(x)
                    line = line[:i] + line[i+1:]
                    did_reorder = True
                    break

            if not did_reorder:
                pt2_total += int(ordered[len(ordered)//2])
                break

print(pt1_total)
print(pt2_total)
