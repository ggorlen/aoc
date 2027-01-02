def main():
    x = 1
    cycle = 0
    total = 0
    position = 0
    screen_length = 40
    screen = []

    def step():
        nonlocal cycle
        nonlocal position
        nonlocal total
        cycle += 1

        if cycle % screen_length == (screen_length // 2):
            total += x * cycle

        if abs(x - (position % screen_length)) < 2:
            screen.append("#")
        else:
            screen.append(".")

        position += 1

    with open("10.txt") as f:
        for line in f:
            if line.startswith("add"):
                for _ in range(2):
                    step()

                x += int(line.split().pop())
            else:
                step()

    print(total)

    for i in range(0, len(screen), screen_length):
        print(''.join(screen[i:i+screen_length]))

main()
