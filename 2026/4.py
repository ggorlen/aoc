def find_repeat_length(s):
    for chunk_size in range(1, len(s)):
        valid = True
    
        for j in range(0, len(s), chunk_size):
            if j + chunk_size >= len(s):
                extra = j + chunk_size - len(s)
    
                if s[:chunk_size-extra] != s[j:j+chunk_size-extra]:
                    valid = False
                    break
            elif s[:chunk_size] != s[j:j+chunk_size]:
                valid = False
                break
    
        if valid:
            return chunk_size
    
    return len(s)

total = 0

with open("4.txt") as f:
    for line in f:
        line = list(line.strip())
        colors = set([x for x in line if x != "?"])

        if len(colors) < 2:
            total += 1 # fill with one color
            continue

        best = len(line)

        def fill(i=0):
            global best

            if i >= len(line):
                best = min(best, find_repeat_length(line))
                return

            if line[i] != "?":
                fill(i + 1)
                return

            for color in colors:
                line[i] = color
                fill(i + 1)
                line[i] = "?"

        fill()
        total += best

print(total)

# pt 2, much simpler but wasn't able to correctly apply
# it to part 1, so there may be a subtle bug in it.
total = 0

with open("4.txt") as f:
    s = "".join([x.strip() for x in f.readlines()])

for chunk_size in range(1, len(s)):
    valid = True
    chars = list(s[:chunk_size])

    for j in range(0, len(s), chunk_size):
        i = -1

        for k in range(j, j + chunk_size):
            i += 1

            if i >= len(chars) or k >= len(s):
                break

            if chars[i] == "?" and s[k] != "?":
                chars[i] = s[k]
            elif chars[i] != "?" and s[k] != "?" and chars[i] != s[k]:
                valid = False
                break

    if valid:
        print(chunk_size)
        break
