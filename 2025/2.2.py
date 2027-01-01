total = 0

with open("2.txt") as f:
    for line in f:
        for chunk in line.strip("\n ,").split(","):
            start, end = [int(x) for x in chunk.split("-")]

            for x in range(start, end + 1):
                x = str(x)

                for step in range(1, len(x)):
                    valid = True
                    chunk = x[:step]

                    for i in range(0, len(x), step):
                        if x[i:i+step] != chunk:
                            valid = False
                            break

                    if valid:
                        total += int(x)
                        break

print(total)
