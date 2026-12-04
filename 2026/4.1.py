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
    for line in f.readlines():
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
