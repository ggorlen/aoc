def is_valid_chunk_size(s, chunk_size):
    required = list(s[:chunk_size])

    for j in range(0, len(s), chunk_size):
        i = -1

        for k in range(j, j + chunk_size):
            i += 1

            if k >= len(s):
                break
            elif required[i] == "?" and s[k] != "?":
                required[i] = s[k]
            elif required[i] != "?" and s[k] != "?" and required[i] != s[k]:
                return False

    return True


def find_shortest_repeat(s):
    for chunk_size in range(1, len(s) + 1):
        if is_valid_chunk_size(s, chunk_size):
            return chunk_size


with open("4.txt") as f:
    lines = [x.strip() for x in f.readlines()]
    print(sum([find_shortest_repeat(x.strip()) for x in lines]))
    print(find_shortest_repeat("".join(lines)))
