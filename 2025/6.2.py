with open("6.txt") as f:
    lines = [x.strip("\n") for x in f.readlines()]

total = 0
operands = []
rotated = list(enumerate(zip(*lines[::-1])))

for i, line in rotated:
    if line[0] in "+*":
        op = line[0]
        operands.append(int("".join(line[1:][::-1])))
    elif not all(x == " " for x in line):
        operands.append(int("".join(line[::-1])))

    if all(x == " " for x in line) or i == len(rotated) - 1:
        if op == "+":
            total += sum(operands)
        else:
            x = 1

            for op in operands:
                x *= op

            total += x

        operands = []

print(total)
